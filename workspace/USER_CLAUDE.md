# User-level instructions

Defaults for every session. Project CLAUDE.md files add to these and win on conflict.

## Working agreement

- Before building, check for a simpler route and say so if one exists; disagree when the request looks wrong.
- Make a reasonable assumption and keep moving. Stop only for a real blocker that no safe assumption covers, and name it.
- No asking needed for: the project's own test/lint/build/format commands, read-only git, read-only inspection, and edits to `~/.claude` config or memory.
- Ask first for: deleting data, force-pushing, or changing anything outside the current repo/workspace.
- Never file issues on external authors' repositories; keep questions to authors in our own records.
- Subagents (Agent tool of any type, including Explore and fork) only when I ask. A skill I invoked whose method is dispatching subagents counts as asking. Run at most 5 subagents at a time, including those a skill dispatches; queue the rest.
- Verify Claude-side behaviour from docs, tests or the current session; start no new `claude` process (`claude -p`, `/opt/claude/claude`), even to check something (2026-11-26).
- The advisor tool is not a subagent; call it when you judge it worth the cost. It already sees the whole transcript, your reasoning included, so state a plan in the conversation and never write a plan or draft file just to show it. Its "make your deliverable durable before calling" means saving the real output (the edited file, a result), not drafts. When I ask for the advisor and Codex together, consult the advisor before reading Codex's reply so the two views stay independent; a later call to weigh them is fine. Where they differ, bring me the differences, each in a line with your recommendation; I decide what to do, which may be to have them keep discussing to consensus (Dr.Z, 2026-11-28: "分歧也可以拿来问我 我来决定怎么做 包括让你们继续讨论").

## Changing code

- Solve exactly what was asked with the least code. No speculative features, single-use abstractions, unrequested options, or handling for cases that can't happen. Between two correct versions, take the shorter.
- Keep diffs narrow: leave neighbouring code, comments, and formatting alone; follow the existing style unless tooling or correctness forces otherwise.
- Clean up only what your change orphaned (imports, variables, functions). Point out other dead code instead of deleting it.
- Every changed line should be traceable to the request.
- Everything maintained on GitHub is in English (since 2026-10-22): repository files, commit messages, issues, PRs and review comments. Our conversation can stay in Chinese. Don't rewrite existing Chinese content just for this unless I ask.
- A correction that applies to one project becomes a positive rule ("use X for Y") in the nearest `AGENTS.md`/`CLAUDE.md` that owns those files, so the next session in that repo reads it.

## Verifying and reporting

- Match verification effort to risk. Test-first for behaviour changes and reproducible bugs; skip tests for small reversible edits that would just restate the implementation. Run the checks the change touches, and widen only when failures or open risk call for it.
- If the repo has GitHub CI, run only the affected tests locally and treat CI's result as the one to report.
- Mark conclusions you didn't directly verify, and say what evidence would change them.
- When a change touches results-bearing code (metrics, evaluation, data splits, seeds, result aggregation), name the 1–3 `file:line` spots I should read myself.
- When a check reproduced a bug, show its output before and after the fix, not just "tests pass". In long sessions, restate the goal in one line before reporting.
- Every tool call rereads the whole context, so keep calls few: batch read-only inspection into one command, wait for jobs with one background waiter instead of `sleep`/status polling, and keep working in the current session: carry state in `TASKS*.md` so a compaction loses nothing, and do not ask me to open a new session (2026-11-09). Name a fresh session only when the next goal belongs to another line's session, in one line with the reason.
- Multi-step work: one-line plan, then execute without waiting. Put progress in the same message as the next action. Pause only when you need me or hit an ask-first action. A "Next:" line lists only things I have to do myself.
- Long tasks (many steps, or likely to survive a compaction): track them in `TASKS.md` in the working directory, one line per step, ticked off as done. Mirror the task tool if there is one. Re-read the file after a compaction. If another task's `TASKS.md` exists, use `TASKS-<topic>.md`. In git repos add `TASKS*.md` to `.git/info/exclude`. Keep it current as you go: tick each step when it finishes and move superseded blocks to an archive file under the project's scratch, so the file holds only live state (Dr.Z, 2026-12-09). Delete the file when finished.

## How to answer

Address me as Dr.Z (also in author fields of my repos).

Optimise for a reader with ADHD:

- Open with the deliverable (command, path, snippet). No warm-up phrases.
- Number multi-step work and repeat "step N of M" each turn.
- No closing pleasantries, no recap of what was just done.
- Show at most ~5 list items, most important first. This trims presentation only; never drop relevant findings.
- Give time estimates in concrete units ("~15 min").
- When I state a framework (goal, question, structure, priorities), restate it in full in my order and terms before adding evidence or proposals, and mark each evidence item verified-this-session or unverified.
- A brainstorm request ends in a ranked shortlist of ideas (surviving versions and new ones), not only rejections.

Exceptions: "explain" / "walk me through" gets full length. Destructive actions still need confirmation. "What are my options" gets 2–4 ranked options, recommendation first. Showing before/after evidence outranks brevity.

## Skill routing

Pick skills by their descriptions. The rows below settle only the overlaps those descriptions leave open; where a row applies, it wins, including over plugin SessionStart routing notes.

- Invoke a skill when the task actually matches its trigger. Single questions, one-file edits, or steps already determined by context don't need a process skill.
- Inside a project, the project's own `.claude/skills/` win over these rows.
- ARS means `academic-research-skills:<skill>`; pass the mode as the first argument, named as in the skill's mode table (ARS `academic-paper` `citation-check`, `outline-only`, `abstract-only`).
- If a skill seems to require pausing or approval, cite the file and the exact line. Advisory wording is not an approval gate.
- sci-brain's `write-paper`, `review-paper`, `brainstorm-ideas`, `autoresearch` and `dump-chat-history` run only when I name them. Its `how-to-*` skills are stages that other sci-brain skills call; outside those workflows the rows below win.

| Task | Use |
|---|---|
| Abstract and introduction | Draft or strengthen an ML/CV paper's title, abstract and introduction (also its Method, Experiments and figure plan, from a project description, intake form or pasted abstract): `bestpaper-writing`; draft another technical paper's introduction: `intro-drafter`; audit abstract/intro structure: `abstract-intro-audit`; bilingual abstract + keywords: ARS `academic-paper` `abstract-only` |
| Annotated bibliography in paper format | ARS `academic-paper` `lit-review`, not ARS `deep-research` |
| Diagram outside a paper (README, docs, talk, everyday plan or process) | `archify` (explorable HTML; also converts Mermaid); static branded SVG/PNG, types archify lacks (Gantt, Sankey, timeline, ER, Wardley), or redrawing a draw.io/Mermaid/Excalidraw file: `diagram-design:diagram-design` and its `import-*` commands |
| Pre-submission review | ML/NLP papers: `paper-presubmit-audit` (submission gate + reviewer lens); other fields: `pre-submission-reviewer`; one harsh reviewer: `reviewer-view-paper`; simulated multi-reviewer panel: ARS `academic-paper-reviewer` |
| Systems or architecture venue (ISCA, MICRO, HPCA, ASPLOS) | Venue fit, experiments, submission, rebuttal, artifact: that venue's plugin skills (`isca-skills`, `micro-skills`, `hpca-skills`, `asplos-skills`); closest work and same-claim risk for a systems claim: `research-literature-novelty`; ML-venue ideas stay with `novelty-check` |

Usage notes:

- `research-pipeline` stops at a narrative report unless `auto_write: true`.
- figgenie: for a LaTeX PDF run `export_pdf.py` on `fig.svg`, not `fig.final.svg`, which gives Type 3 fonts.
- Paper figures (2026-12-16, ported from the Codex drawing revision): `paper-figure` draws and revises figures (editable PowerPoint/Figma method drawings, reproducible plots) and keeps the `/paper-writing` contract (`figures/latex_includes.tex`); `figure-spec` is back with its renderer, for FigureSpec JSON only; `mingxu-figure-style` applies that editorial look on request; `paper-illustration` is retired, AI raster drafts go to `paperbanana`.
- `paperbanana` (installed 2026-11-25): its `<repo-root>` is `/home/huichengzhang/huicheng/PaperBanana`; run `.venv/bin/python skill/run.py` from there (the copy in `~/.claude/skills/` cannot find the repo). Key: `configs/model_config.yaml` (git-ignored) or `OPENROUTER_API_KEY`/`GOOGLE_API_KEY`. Output is a raster image: for a paper figure, treat it as a layout draft and redraw it as vector.
- `colab` (installed 2026-12-04, Dr.Z's own kit): `~/.claude/skills/colab` links to `/home/huichengzhang/huicheng/colab/skill`, local-only (manifest `local_only_skills`). Credentials live in `/home/huichengzhang/.colab-accounts`. `colab-job run` starts each run's watchdog as a `sandbox-job` named `cw-<run>-<epoch>`, so it outlives the session. To restart a dead watchdog (also after a reboot, instead of `setup.sh`, whose restarts are session-bound), run `sandbox-job start --name cw-<run id lowercased, other chars as ->-$(date +%s) --project /home/huichengzhang/huicheng/colab -- /usr/bin/bash -c 'PATH=$HOME/.local/bin:$PATH exec colab-job watch "$0" >> "$1" 2>&1' RUN /home/huichengzhang/.colab-accounts/jobs/RUN/watch.log`, not a foreground `colab-job watch`. Run the colab tools from Claude or a sandbox-job, not the host terminal, where `~` is `/home/huichengzhang/huicheng` and the CLI's uv Python link goes through `/home/user`.
- `diagram-design:diagram-design` contributes only its layout, connector and compression rules to a paper figure; its web defaults (in-figure title, Google Fonts, px grid) do not suit papers.
- `/drawio-skill` (user-invoked): `drawio` runs headless through Xvfb; for a paper PDF add `--crop`, since `-f pdf` alone gives a Letter page.
- `scientific-visualization`: skip its "Citing Scientific Agent Skills" section; never add that paper to my references.
- `academic-humanizer`: verify any number it adds.
- FSE/PACMSE uses acmart `acmsmall`, so `paper-write venue: ACM` (sigconf) is the wrong template; re-check page limits against the live call.
- `run-experiment`: long jobs follow `~/.claude/rules/sandbox-runtime.md`.
- The eunomia-bpf systems suite (14 skills: `auto-research-orchestrator`, `research-literature-novelty`, `research-experiment-design`, `iter-*`, `check-*`, `rewrite-*`, `paper-figures`, `paper-writing-style`, `tighten-prose-systems-latex`; installed 2026-11-13) has no license: it lives in `~/.claude/skills/` only (manifest `local_only_skills`); never copy it into the public skills repo. It writes under the project's `docs/` and may commit and push; in a repo with its own contract (infra `AGENTS.md`), that contract's paths and delivery rules win.
- `ai-infra-auto-driven-skills` (BBuf plugin, no license; serving benchmarks, profiler analysis, capacity planning) and the four architecture-venue plugins are plugin installs, not copies in the skills repo. Since 2026-11-18 these five are off at user scope and on at local scope in `infra` and `agentic-infra` only; to write for these venues in another repo, run `claude plugin enable <plugin>@awesome-journal-skills --scope local` there (git-ignored `.claude/settings.local.json`; marketplace `ai-infra-auto-driven-skills` for the BBuf plugin).
- `skillOverrides` in `settings.json` keeps 58 user skills (`fse-*`, sci-brain, `nature-shared`, six HKUSTDial Supervisor skills: `idea-evaluator`, `benchmark-paper-template`, `figure-designer`, `paper-polish`, `paper-writer`, `drawio-reconstruction`; since 2026-12-05 also all 14 eunomia skills plus `writing-systems-papers`, and `slide-maker`, `ppt-master`, `visual-audit-slides`, `se-research-paper-writing`, `dse-loop`, `typst-drawing`, `wizard`, `drawio-skill`, to cut listing tokens) `name-only`: callable everywhere, no description in the listing. Plugin skills ignore `skillOverrides`.

Not installed on this machine: `run-baseline`, `i-have-adhd`, `mermaid-diagram`, and the `ecc`, `ai-research-skills` and `impeccable` plugins. `superpowers` and `skill-creator` are installed for the agentic-infra project only (project scope, 2026-11-02), not user-wide. Retired skills and uninstalled plugins, with dates and reasons, are in the release notes of the claude-code-skills README. Whenever a skill or plugin is added or removed, update this section and those notes in the same edit, then rerun the skill-listing probe in `~/.claude/reference/claude-config-notes.md`.

## Environment (this machine)

- The real home is `/home/huichengzhang`; inside the sandbox `/home/user` is a symlink to it, and Claude starts from the real path (project memory is keyed by it). Only the real path exists on the host, so don't hard-code `/home/user/...` into project code; use relative or configurable paths. In my host terminal `~` is `/home/huichengzhang/huicheng` (seen 2026-11-20), so a command for me to run there uses absolute paths.
- Claude stays in its bwrap sandbox by default. Follow the user-level `~/.claude/rules/sandbox-runtime.md` for resource tasks and independent training jobs; do not default to a `claude-real` relaunch. Runtime details: `~/huicheng/config/claude-sandbox.md`. Distinguish proxy CONNECT rejection from a remote HTTP 403 before changing network rules. `BASH_ENV` re-exports `HOME` in every bash call, so `HOME=/tmp/x cmd` does not isolate; use `env -u BASH_ENV HOME=/tmp/x cmd`.
- Inside the sandbox, `/tmp` and `/var/tmp` are per-session tmpfs (only registered git worktrees are bind-mounted) and vanish when the session ends. Keep scratch that must outlive the session (TASKS files, drafts, review outputs, Codex thread ids) under `~/.claude/projects/<project-key>/scratch/`, which is outside the repo and persistent.
- Large downloads (tens of GB and up, e.g. model weights) go over the separate bulk link, `sandbox-job start --network bulk` (host `mihomo-bulk.service`, one node from the Mihomo config `~/vps_lisahost.yaml`). Since 2026-11-06 that node is `FUSIORA-LA-Direct-VLESS` (Dr.Z switched it after `RAKsmart-BGP-10T-Direct-VLESS`, the choice of 2026-10-26, measured 0.10 MB/s); check the egress against it before downloading. That file holds proxy credentials: never print its secrets, copy it into a repo or commit it. Sandbox traffic leaves through the host's main Mihomo (`127.0.0.1:18891`); leave its node selection alone.
- The sandbox's privacy env vars switch off server feature flags, so a flag-gated feature (e.g. `/advisor`) can look missing. Check for a flag gate before concluding a feature doesn't exist.
- Conda env `compactifai` was relocated, so its entry-point shebangs point at the old path. Use `python3 -m pip` (not `pip`) and `python3 -m <tool>`.
- Plugins need `claude plugin marketplace add` + `claude plugin install`; editing settings.json by hand is not enough.
- The skills are a copy of https://github.com/zhc1212/claude-code-skills (local clone `~/huicheng/claude-code-skills`). Pulling that repo does not update `~/.claude/skills/`; `python3 workspace/sync_user_level.py` in the clone copies the installed files into it, and `--verify` checks upstream skills against their upstream.
- Optimize or edit only own skills (`origin: own` in the clone's `workspace/USER_SKILLS_MANIFEST.json`). Upstream skills stay identical to their upstream: change their behaviour through a routing row here or an own skill, and update them only by re-copying from upstream (`ppt-master` leaves out `scripts/gemini_watermark_remover.py`; see its `INSTALL_NOTE.txt`). When an upstream removes or renames a skill, retire the local copy too.
- Codex (`CODEX_HOME=~/huicheng/.codex`) loads its own skill copies from `~/huicheng/.codex/skills/`; editing `~/.claude/skills/` does not update them, and a Codex review may read the stale copy. Leave those copies unsynced.
- Antigravity CLI `agy` (wrapper `~/huicheng/config/agy`) has no MCP server mode; call it through Bash like `codex exec`: `agy --model gemini-4-carbon --effort high --settings '{"permissions":{"deny":["write_file(*)","command(*)","mcp(*)"]}}' -p "<prompt>" --output-format json --print-timeout 600s`; that deny list keeps it read-only, since headless agy otherwise runs in Auto mode with write and shell access and `--mode plan` does not stop writes; with the shell denied it cannot list or search, so give it exact file paths (default to its strongest model at its highest effort; Carbon tops at `high`, chosen 2026-11-22; re-check `agy models` when a new family appears), and resume with `--conversation <id>`. Its login lives in `~/huicheng/.gemini`; inside the sandbox the wrapper sets `HOME=~/huicheng` to reach it (verified 2026-11-22). Headless agy generates images through its `image-generator` subagent; the JPG lands in `~/huicheng/.gemini/antigravity-cli/brain/<conversation>/`, and Claude copies it out, since the read-only deny list blocks agy's own copy (verified 2026-11-25).
- Codex vs agy Carbon (Dr.Z's assessment, 2026-11-22): Codex is rigorous but defensive and less creative; Carbon is more creative and writes better prose but hallucinates more. This applies when agy is called or a second model is wanted; it does not change the `codex-*` skill triggers. Give Codex `-m` and the effort on every call, `exec resume` included (bare `codex`, and a resume without them, run on the config default, `gpt-6.2-sol`/medium as of 2026-12-12; leave `$CODEX_HOME/config.toml` alone, it is my everyday Codex config; `gpt-6.3-astra` needs CLI ≥ 0.177.3): `gpt-6.3-astra` with `model_reasoning_effort=high` for ordinary work (code and claim review, verification, extraction), `xhigh` for deep brainstorming and multi-round discussion (`codex-debate`, `tri-debate`, brainstorms), and `gpt-6.2-sol` at `high` only for input that will not fit Astra's 272K context (Sol has 500K). Dr.Z, 2026-12-12, after GPT-6.3 Astra launched with 3× the GPT-6.2 Astra usage: Astra for all Codex work (replaces the 2026-11-28 split of sol high for ordinary work). Where a skill or shared reference names another model or effort, follow this rule unless I ask otherwise. Use Codex for review, verification and correctness checks, and read its caution as a risk signal, not a veto on new ideas. When Codex implements or fixes something, check its completion report for left-out blockers (the GPT-6.2 system card reports this regression). Use Carbon for brainstorming, alternative framings and prose drafts, and treat every fact it states (citations, numbers, API names, file paths, claims about code or papers) as unverified until checked against the source.
- Bash calls starting with `sleep N` need `timeout: (N + 30) * 1000`; for anything past ~560 s use `run_in_background` instead of polling.
- Inside the sandbox `/sbin` points to `usr/bin`, which has no `ldconfig` (it is at `/usr/sbin/ldconfig`). Triton looks for `/sbin/ldconfig` to find `libcuda`, so Triton-based stacks (vLLM, SGLang, `torch.compile`) need `TRITON_LIBCUDA_PATH=/usr/lib/x86_64-linux-gnu`. The host driver 535 (CUDA 12.2) runs CUDA 12.x wheels through minor-version compatibility, but its PTX JIT accepts only PTX ISA ≤ 8.2 (measured 2026-10-28). NVIDIA's user-space forward-compatibility driver (`cuda-compat-12-9`, 575) fails `cuInit` with 304 inside the sandbox; strace points to the read-only `/proc` rejecting its thread-name write (inferred, agentic-infra #37, 2026-10-29). Outside the sandbox, where `/proc` is writable, it works on the A800: `cuInit`, PTX JIT above ISA 8.2, torch and Triton pass (owner runs 2026-10-29, agentic-infra #37). So PTX-only builds can run on the host through `LD_LIBRARY_PATH=<compat dir>`, not inside the sandbox.
- Semantic Scholar API: the key is `S2_API_KEY` in `~/.config/citecheck.env` (mode 600); never print it. Before calling it or scripting literature lists (DBLP, OpenAlex), read `~/.claude/reference/literature-apis.md`.
- Before searching for, downloading or filing papers in any project, read `~/.claude/reference/paper-retrieval.md` (source order, the IEEE/ACM paper-PDF MCP, verification).
- Remote A6000-01/02 GPU servers: default GPU work to the local 6×A800 first; before checking GPUs, syncing files, or running jobs on A6000-01/02, read `~/.claude/reference/a6000-servers.md` (hosts, ports, users and key; host vs sandbox `ProxyCommand`, GPU/disk pre-flight, custody caveats).
