#!/usr/bin/env bash
# Blind checks of a figure by fresh Codex threads that see pictures only (flags follow shared-references/codex-cli.md).
# blind.sh read OUT FIG [FIG ...]             one cold reader per figure: what does the picture say?
# blind.sh glance OUT DRAFT APPROVED    three hurried readers per figure, small picture, low effort: which one is easier, and where are they stuck?
# blind.sh mute OUT FIG.pdf [FIG.pdf ...]     the same with every word and symbol removed: what does the drawing alone show?
# blind.sh change OUT FIG.pdf[@x0,y0,x1,y1] ...   three readers per figure or panel (box from 0 to 1), no words: what moves, from where to where?
# blind.sh part OUT FIG.pdf@x0,y0,x1,y1 ...   three readers per panel, words kept: what happens in it, and which mark is least clear?
# blind.sh keep OUT LIST FIG [FIG ...]        three readers per figure, whole picture: is each line of LIST (one thing that must stay true) still so? Tally at the end
# blind.sh rank OUT FIG [RIVAL ...] EXEMPLAR...   shuffled, equal image widths, composition only
# blind.sh pair OUT TASK.txt A.pdf B.pdf   same print scale, two orders. TASK describes the reader question only
# blind.sh review OUT MAIN.tex LABEL=FIG [LABEL=FIG ...]   one reviewer per figure, with its caption and citing paragraphs
# READER=agy in front of the command asks the Antigravity CLI instead of Codex; it sees the same pictures, read-only. review and mute run at
# low effort there and read at medium, since higher ones ran into the time limit (effort=high in front overrides).
# FIG is a PDF or an image. Replies and keys are printed and kept in OUT; the reader works in a temporary folder that holds only the pictures.
# Exit 2 for incomplete reader evidence. For keep, exit 1 for a loss on the first figure.
set -eu
if [ "$#" -lt 3 ]; then echo "Usage: blind.sh MODE OUT INPUT..." >&2; exit 2; fi
case ${READER:-codex} in
  codex|agy) ;;
  *) echo "INCOMPLETE: READER must be codex or agy" >&2; exit 2 ;;
esac
here=$(cd "$(dirname "$0")" && pwd); mode=$1; [ "${READER:-codex}" = agy ] && case $mode in review|mute) effort=${effort:-low};; read) effort=${effort:-medium};; esac; mkdir -p "$2"; out=$(realpath -m "$2"); shift 2
lean="--disable multi_agent --disable apps --disable plugins --disable browser_use --disable computer_use --disable image_generation --disable goals --disable tool_suggest --disable skill_search --disable in_app_browser"
read_picture() { # read_picture DIR PROMPT PICTURES : reply and log go to DIR
  if [ "${READER:-codex}" = agy ]; then
    (cd "$3" && timeout 420 "${AGY:-$(command -v agy || echo "$HOME/huicheng/config/agy")}" --model gemini-4-carbon --effort ${effort:-high} --settings '{"permissions":{"deny":["write_file(*)","command(*)","mcp(*)"]}}' \
      --output-format json --print-timeout 400s -p "Open these images and look at them, and read no other file: $(ls -d "$3"/*.png | tr '\n' ' ')
$(cat "$2")" > "$1/log.jsonl" 2> "$1/err.txt") || return 1
    python3 -c 'import json,sys
try:
    d=json.load(open(sys.argv[1]))
except ValueError:
    sys.exit(1)
r=d.get("response") if isinstance(d,dict) else None
if not isinstance(r,str) or not r.strip() or d.get("status")=="ERROR":
    sys.exit(1)
open(sys.argv[2],"w").write(r)' "$1/log.jsonl" "$1/reply.md"
    return
  fi
  local i=() k; for k in $(seq "$(ls "$3" | wc -l)"); do i+=(-i "$k.png"); done
  (cd "$3" && timeout 420 codex -c model_reasoning_effort=${effort:-high} -c skills.include_instructions=false -c agents.enabled=false \
    exec $lean --json --skip-git-repo-check -m gpt-6.3-astra "${i[@]}" -o "$1/reply.md" - < "$2" > "$1/log.jsonl" 2>&1)
}
ask() {
  if ! read_picture "$@" || ! grep -q '[^[:space:]]' "$1/reply.md" 2>/dev/null; then
    # Keep diagnostic logs local. A partial reply from a failed process is invalid.
    if [ -f "$1/reply.md" ]; then mv "$1/reply.md" "$1/partial.md"; fi
    return 1
  fi
}
n=0; run=$(mktemp -d "$out/$mode.XXXX"); tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
if [ "$mode" = read ]; then
  for f in "$@"; do n=$((n + 1)); mkdir "$run/$n"; python3 "$here/exemplars.py" lineup "$tmp/$n" "$f" > "$run/$n/key.txt" || exit 1; ask "$run/$n" "$here/blind_read.txt" "$tmp/$n" & done
elif [ "$mode" = glance ]; then
  effort=low; for f in "$@"; do for k in 1 2 3; do n=$((n + 1)); mkdir "$run/$n"; python3 "$here/exemplars.py" lineup "$tmp/$n" "$f" > "$run/$n/key.txt" || exit 1
    python3 -c 'import sys; from PIL import Image; i = Image.open(sys.argv[1]).convert("RGB"); i.resize((900, round(i.height * 900 / i.width)), 3).save(sys.argv[1])' "$tmp/$n/1.png"; ask "$run/$n" "$here/blind_glance.txt" "$tmp/$n" & done; [ $((n % 6)) = 0 ] && wait; done
elif [ "$mode" = mute ]; then
  for f in "$@"; do n=$((n + 1)); mkdir "$run/$n"; python3 "$here/mute.py" "$f" "$run/$n/mute.png" && python3 "$here/exemplars.py" lineup "$tmp/$n" "$run/$n/mute.png" > "$run/$n/key.txt" || exit 1; echo "$f" >> "$run/$n/key.txt"; ask "$run/$n" "$here/blind_mute.txt" "$tmp/$n" & done
elif [ "$mode" = change ] || [ "$mode" = part ]; then
  effort=low; keep=; [ "$mode" = part ] && keep=words; for f in "$@"; do b=0,0,1,1; case $f in *@*) b=${f##*@}; f=${f%@*};; esac; for k in 1 2 3; do n=$((n + 1)); mkdir "$run/$n"; python3 "$here/mute.py" "$f" "$run/$n/mute.png" "$b" $keep && python3 "$here/exemplars.py" lineup "$tmp/$n" "$run/$n/mute.png" > "$run/$n/key.txt" || exit 1
    echo "$f $b" >> "$run/$n/key.txt"; ask "$run/$n" "$here/blind_$mode.txt" "$tmp/$n" & done; [ $((n % 6)) = 0 ] && wait; done
elif [ "$mode" = keep ]; then
  effort=low; list=$1; shift
  if ! grep -q '[^[:space:]]' "$list" || [ "$#" -eq 0 ]; then echo "INCOMPLETE: need a checklist and figure" >&2; exit 2; fi
  for f in "$@"; do for k in 1 2 3; do n=$((n + 1)); mkdir "$run/$n"; python3 "$here/exemplars.py" lineup "$tmp/$n" "$f" > "$run/$n/key.txt" || exit 1
    { cat "$here/blind_keep.txt"; echo; awk 'NF {print ++i ". " $0}' "$list"; } > "$run/$n/ask.txt"; ask "$run/$n" "$run/$n/ask.txt" "$tmp/$n" & done; [ $((n % 6)) = 0 ] && wait; done
elif [ "$mode" = pair ]; then
  if [ "$#" -ne 3 ] || ! grep -q '[^[:space:]]' "$1"; then
    echo "INCOMPLETE: pair needs a neutral question file and two figures" >&2
    exit 2
  fi
  printf '%s\n' "$2" "$3" > "$run/inputs.txt"
  python3 "$here/exemplars.py" pair "$tmp" "$2" "$3" > "$run/orders.txt" || exit 2
  for n in 1 2; do
    mkdir "$run/$n"
    sed -n "${n}p" "$run/orders.txt" > "$run/$n/key.txt"
    { cat "$here/blind_pair.txt"; echo; cat "$1"; } > "$run/$n/ask.txt"
    ask "$run/$n" "$run/$n/ask.txt" "$tmp/$n" &
  done
elif [ "$mode" = rank ]; then
  for n in 1 2 3; do mkdir "$run/$n"; python3 "$here/exemplars.py" lineup "$tmp/$n" "$@" > "$run/$n/key.txt" || exit 1; ask "$run/$n" "$here/blind_rank.txt" "$tmp/$n" & done
elif [ "$mode" = review ]; then
  tex=$1; shift
  if [ "$#" -eq 0 ]; then echo "INCOMPLETE: need LABEL=FIG" >&2; exit 2; fi
  for a in "$@"; do n=$((n + 1)); mkdir "$run/$n"; python3 "$here/exemplars.py" lineup "$tmp/$n" "${a#*=}" > "$run/$n/key.txt" || exit 1
    { cat "$here/blind_review.txt"; echo; python3 "$here/context.py" "$tex" "${a%%=*}"; } > "$run/$n/ask.txt" || exit 1; ask "$run/$n" "$run/$n/ask.txt" "$tmp/$n" & done
else echo "unknown mode $mode"; exit 1; fi
wait
status=0
for k in $(seq "$n"); do
  echo "##### $k  $(cat "$run/$k/key.txt")"
  if [ -s "$run/$k/reply.md" ]; then
    cat "$run/$k/reply.md"
  else
    echo "INCOMPLETE: no valid reply from reader $k (see $run/$k)" >&2
    status=2
  fi
  echo
done
if [ "$mode" = pair ] && [ "$status" -eq 0 ]; then
  python3 "$here/pair_tally.py" "$run" || status=2
fi
if [ "$mode" = keep ]; then
  python3 "$here/keep_tally.py" "$run" "$list" "$@" || status=$?
fi
exit "$status"
