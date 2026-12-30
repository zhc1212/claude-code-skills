#!/usr/bin/env bash
# Eval runner for oral-paragraph-audit.
#
# Invokes the skill the real way: `claude -p "/oral-paragraph-audit ..."` in
# headless mode — the personal skill at ~/.claude/skills/oral-paragraph-audit
# is loaded exactly as in an interactive session. No system-prompt injection.
# Every `claude -p` call takes `</dev/null`: headless claude reads stdin, and
# inside a `while read` loop it would swallow the remaining lines.
#
# One command, auto mode:
#   bash evals/run_tests.sh          # regenerates a test only if its saved
#                                    # output is missing or its prompt, the
#                                    # model, or a file in DEPS changed; then
#                                    # runs deterministic marker checks (the
#                                    # gate: output format only)
# Options:
#   bash evals/run_tests.sh 03       # single test
#   bash evals/run_tests.sh --fresh  # force regeneration of all
#   bash evals/run_tests.sh --judge  # + advisory LLM judging (not in exit code)
#   bash evals/run_tests.sh --strict-judge  # the judge counts: exit 1 when a
#                                    # behavior fails, exit 2 when none fails
#                                    # but the judge gave no verdict on some

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SKILL_FILE="$SKILL_DIR/SKILL.md"
DEAI_DIR="$SKILL_DIR/../deai-latex"
DEPS=("$SKILL_FILE" "$SKILL_DIR"/references/*.md "$DEAI_DIR"/SKILL.md "$DEAI_DIR"/references/*.md "$DEAI_DIR"/scripts/audit_style.py
      "$SKILL_DIR"/scripts/*.py "$SKILL_DIR"/../notation-audit/SKILL.md "$SKILL_DIR"/evals/heldout/*/*.tex "$SKILL_DIR"/evals/heldout/*/*/*.tex)
GEN_MODEL="${GEN_MODEL:-sonnet}"
GEN_TIMEOUT="${GEN_TIMEOUT:-300}"
JUDGE_MODEL="${JUDGE_MODEL:-opus}"
EVALS_DIR="$SKILL_DIR/evals"
RESULTS_DIR="$EVALS_DIR/results"
[ "$GEN_MODEL" = sonnet ] || RESULTS_DIR="$EVALS_DIR/results-$GEN_MODEL"
mkdir -p "$RESULTS_DIR"

GREEN='\033[0;32m'; RED='\033[0;31m'; YELLOW='\033[0;33m'; NC='\033[0m'

FRESH=0; JUDGE=0; STRICT=0; TEST_ID=""
for arg in "$@"; do
    case "$arg" in
        --fresh) FRESH=1 ;;
        --judge) JUDGE=1 ;;
        --strict-judge) JUDGE=1; STRICT=1 ;;
        *) TEST_ID="$arg" ;;
    esac
done

det_pass=0; det_fail=0; gen_err=0
adv_pass=0; adv_fail=0; adv_skip=0

extract_claude_response() {
    python3 -c "
import sys, json
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    try:
        d = json.loads(line)
        if d.get('type') == 'result':
            print(d.get('result',''))
            break
    except: pass
"
}

yaml_get() {
    python3 -c "
import yaml
d = yaml.safe_load(open('$1'))
v = d.get('$2') or []
if isinstance(v, str): print(v.replace('{EVALS}', '$EVALS_DIR'))
else:
    for x in v: print(x)
"
}

check_markers() {
    python3 - "$1" "$2" <<'PYEOF'
import sys, re, yaml
out = open(sys.argv[1], encoding='utf-8', errors='ignore').read()
d = yaml.safe_load(open(sys.argv[2]))
fails = 0
LABEL = r"""^\W{0,4}(?:(?:Decisions\ for\ the\ author|Section\ pass|Paper\ pass|New\ result|Section\ role|Strengths|Restructure\b[^:\n]*
    |Revised\ ¶|Re-audit|Length|Finding\ summary|Added\ facts|Recheck|High-impact\ passages
    |(?:\d[a-c]?\.\ )?(?:Sentence\ level|Transitions|Structure|Density|¶\ bridge|Consistency|First\ use|Placement|De-AI|Section|Claims|Formulas))\W{0,3}:
    |F\d+\W{0,3}\[?(?:BLOCKING|MAJOR|MINOR)\b|S\d+\W*$|¶\ )"""
def zone(label):
    """The text under every line that starts with this label, up to the next label: the audit quotes the original, so a search of the whole output proves nothing about the revision."""
    marks = [m.start() for m in re.finditer(LABEL, out, re.M | re.X | re.I)] + [len(out)]
    return "\n".join(out[i:j] for i, j in zip(marks, marks[1:]) if re.match(r"\W{0,4}" + label, out[i:j], re.I))
for key, text in (("markers", out), ("in_revised", zone("Revised ¶")), ("in_decisions", zone("Decisions for the author"))):
    for kind in ("required", "forbidden"):
        for pat in d.get(f"{kind}_{key}") or []:
            if bool(re.search(pat, text, re.IGNORECASE | re.MULTILINE)) == (kind == "required"):
                print(f"PASS {kind} {key} {pat}")
            else:
                print(f"FAIL {kind} {key} {pat}")
                fails += 1
m = re.search(r'Finding summary\W{0,3}:\s*\**(\d+) Blocking\s*/\s*(\d+) Major\s*/\s*(\d+) Minor', out)
if m:
    sev = [x.upper() for x in re.findall(r'^\W{0,4}F\d+\W{0,3}\[?(BLOCKING|MAJOR|MINOR)\b', out, re.M | re.I)]
    got = (sev.count('BLOCKING'), sev.count('MAJOR'), sev.count('MINOR'))
    want = tuple(int(g) for g in m.groups())
    if got == want:
        print(f"PASS summary-count {want}")
    else:
        print(f"FAIL summary-count: summary {want}, F-lines {got}")
        fails += 1
elif re.search('Finding summary', out):
    print("FAIL summary-count: the summary line does not parse")
    fails += 1
sys.exit(0 if fails == 0 else 1)
PYEOF
}

run_test() {
    local test_file="$1"
    local test_name; test_name=$(basename "$test_file" .yaml)
    local output_file="$RESULTS_DIR/${test_name}.output.md"

    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  Test: $test_name"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if ! python3 -c "
import yaml, sys
d = yaml.safe_load(open('$test_file'))
sys.exit(0 if d.get('prompt') and d.get('required_markers') else 1)"; then
        echo -e "  ${RED}SCHEMA ERROR: missing prompt or required_markers${NC}"
        gen_err=$((gen_err + 1)); return
    fi

    # regenerate only when stale (or --fresh): output missing, or the hash of
    # prompt + model + DEPS changed — marker-only edits never force regen
    local hash_file="$RESULTS_DIR/${test_name}.key.md5"
    local cur_hash
    cur_hash=$( { yaml_get "$test_file" prompt; echo "$GEN_MODEL"; cat "${DEPS[@]}"; } | md5sum | cut -d' ' -f1)
    local need_gen=0
    if [ "$FRESH" -eq 1 ] || [ ! -s "$output_file" ] \
       || [ ! -f "$hash_file" ] || [ "$(cat "$hash_file")" != "$cur_hash" ]; then
        need_gen=1
    fi

    if [ "$need_gen" -eq 1 ]; then
        local prompt; prompt=$(yaml_get "$test_file" prompt)
        echo "  Generating via real skill invocation (claude -p, model=$GEN_MODEL)..."
        local raw_file="$RESULTS_DIR/${test_name}.raw.jsonl"
        local exit_code=0
        CLAUDE_WRAPPER_ASSUME_Y=Y timeout "$GEN_TIMEOUT" claude -p --model "$GEN_MODEL" --output-format json "$prompt" > "$raw_file" 2>/dev/null </dev/null || exit_code=$?
        extract_claude_response < "$raw_file" > "$output_file" 2>/dev/null || true
        if [ $exit_code -ne 0 ] || [ ! -s "$output_file" ]; then
            echo -e "  ${RED}GENERATION ERROR (exit=$exit_code, output empty)${NC}"
            gen_err=$((gen_err + 1)); return
        fi
        echo "$cur_hash" > "$hash_file"
        echo "  Response: $(wc -c < "$output_file") chars → $output_file"
    else
        echo "  Saved output is current — validating without regeneration"
    fi

    # deterministic gate
    local marker_report
    if marker_report=$(check_markers "$output_file" "$test_file"); then
        local n; n=$(echo "$marker_report" | grep -c '^PASS')
        det_pass=$((det_pass + n))
        echo -e "  ${GREEN}✓ markers: ${n}/${n} pass${NC}"
    else
        while IFS= read -r line; do
            case "$line" in
                PASS*) det_pass=$((det_pass + 1)); echo -e "  ${GREEN}✓ ${line}${NC}" ;;
                FAIL*) det_fail=$((det_fail + 1)); echo -e "  ${RED}✗ ${line}${NC}" ;;
            esac
        done <<< "$marker_report"
    fi

    # advisory judge (opt-in)
    if [ "$JUDGE" -eq 1 ]; then
        local output; output=$(head -c 100000 "$output_file")  # Linux takes 128 KiB per argument
        local task; task=$(yaml_get "$test_file" prompt)
        while IFS= read -r behavior; do
            [ -z "$behavior" ] && continue
            local judge_result
            judge_result=$(CLAUDE_WRAPPER_ASSUME_Y=Y timeout 120 claude -p --model "$JUDGE_MODEL" --output-format json "You are a test judge. Given the task a skill received, its output, and one expected-behavior criterion, decide whether the output satisfies the criterion. Judge the behavior; a check number in parentheses is a hint, not a requirement. Read the whole output before answering FAIL.

Answer ONLY 'PASS' or 'FAIL' on the first line, then one sentence of evidence quoting the output.

Expected behavior: $behavior

Task given to the skill:
$task

Skill output:
$output" 2>/dev/null </dev/null | extract_claude_response || echo "SKIP: judge failed")
            local first_line; first_line=$(echo "$judge_result" | head -1)
            if echo "$first_line" | grep -qiE '^\W*PASS\b'; then
                adv_pass=$((adv_pass + 1)); echo -e "  ${GREEN}~ advisory PASS${NC}: $behavior"
            elif echo "$first_line" | grep -qiE '^\W*FAIL\b'; then
                adv_fail=$((adv_fail + 1)); echo -e "  ${YELLOW}~ advisory FAIL${NC}: $behavior"
            else
                adv_skip=$((adv_skip + 1)); echo -e "  ${YELLOW}~ advisory SKIP${NC}: $behavior"
            fi
        done < <(yaml_get "$test_file" expected_behavior)
    fi
}

echo "╔══════════════════════════════════════════╗"
echo "║  oral-paragraph-audit Skill Eval Suite   ║"
echo "╚══════════════════════════════════════════╝"
[ "$FRESH" -eq 1 ] && echo "  Mode: forced regeneration"
[ "$JUDGE" -eq 1 ] && echo "  Advisory LLM judge: enabled"

if [ -n "$TEST_ID" ]; then
    test_file=$(ls "$EVALS_DIR"/${TEST_ID}*.yaml 2>/dev/null | head -1)
    [ -z "$test_file" ] && { echo "Test not found: $TEST_ID"; exit 1; }
    run_test "$test_file"
else
    for test_file in "$EVALS_DIR"/*.yaml; do
        run_test "$test_file"
    done
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo -e "  Deterministic: ${GREEN}${det_pass} pass${NC} / ${RED}${det_fail} fail${NC} / ${YELLOW}${gen_err} generation errors${NC}"
[ "$JUDGE" -eq 1 ] && echo -e "  Advisory:      ${adv_pass} pass / ${adv_fail} fail / ${adv_skip} skip ($([ "$STRICT" -eq 1 ] && echo counted || echo not counted))"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

[ $det_fail -eq 0 ] && [ $gen_err -eq 0 ] || exit 1
[ "$STRICT" -eq 0 ] || [ $adv_fail -eq 0 ] || exit 1
[ "$STRICT" -eq 0 ] || [ $adv_skip -eq 0 ] || exit 2
