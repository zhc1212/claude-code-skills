# Calling Codex through the CLI

Codex CLI 0.154.0 removed `codex mcp-server`, so skills call Codex through Bash.
A skill step written as `codex exec` (with `model`, `config`, `prompt`) starts a
new thread; one written as `codex exec resume` (with `threadId`, `prompt`)
continues an existing thread.

## Model and effort

Pick the row by what the call does (Dr.Z, 2026-12-12: Astra for all Codex work):

| The call does | Model | Effort |
|---|---|---|
| Ordinary work: code and claim review, verification, correctness checks, debugging, extraction, critique of a paper, plan, figure or experiment design | `gpt-6.3-astra` | `high` |
| Deep brainstorming and multi-round discussion: the debates in `debate-protocol.md`, idea generation, `codex-skill-optimizer`'s blind review and debate | `gpt-6.3-astra` | `xhigh` |
| Input that will not fit Astra's 272K context (Sol has 500K) | `gpt-6.2-sol` | `high` |

- When unsure, use `gpt-6.3-astra` at `high`.
- Skill steps name their row's model and effort. A step that names neither, and a
  call outside any skill, picks its row here. An explicit request from the user
  overrides the table.
- Pass both on every call, resume included: a call without them runs on the config
  default in `$CODEX_HOME/config.toml`, `gpt-6.2-sol` at medium (read 2026-12-12).
  Leave that file alone: it is Dr.Z's everyday Codex config. A resume may change
  row, e.g. a brainstorm thread resumed for a review.
- `gpt-6.3-astra` needs CLI 0.177.3 or later; 0.171.0 rejects it ("not supported when
  using Codex with a ChatGPT account"). The `codex` wrapper runs 0.177.3 since 2026-12-12.
- On CLI 0.177.3 (live calls 2026-12-12): `gpt-6.3-astra` at `xhigh`, its `exec resume`
  at `high`, `gpt-6.3-astra` at `high` with `-i`, and `gpt-6.2-sol` at `high` with `-i`
  all answered through these templates.

New thread. It prints the `threadId`, and Codex's reply goes to the `-o` file:

```bash
LEAN="--disable multi_agent --disable apps --disable plugins --disable browser_use \
  --disable computer_use --disable image_generation --disable goals --disable tool_suggest \
  --disable skill_search --disable in_app_browser"
codex -c model_reasoning_effort=<effort> -c skills.include_instructions=false -c agents.enabled=false \
  exec $LEAN --json --skip-git-repo-check -m <model> \
  -o /tmp/codex-reply.md - <<'PROMPT' | jq -r 'select(.type=="thread.started").thread_id'
<prompt>
PROMPT
```

Follow-up in the same thread, with this step's model and effort:

```bash
codex -c model_reasoning_effort=<effort> -c skills.include_instructions=false -c agents.enabled=false \
  exec resume <threadId> -m <model> $LEAN --json --skip-git-repo-check \
  -o /tmp/codex-reply.md - <<'PROMPT' >/dev/null
<prompt>
PROMPT
```

Then read `/tmp/codex-reply.md`.

- Map `model: X` to `-m X`, `cwd: D` to `-C D`, and each `config` key to
  `-c key=value` placed before `exec`. A `-c` after `exec` replaces every earlier
  `-c`, including the wrapper's sandbox default below.
- Keep `$LEAN`, `skills.include_instructions=false` and `agents.enabled=false` on
  every call: they stop Codex from spawning sub-agents and drop its skill listing and
  app/browser tools, which every request otherwise resends (first request 29.6K → 17.3K
  input tokens, CLI 0.167.0, 2026-11-20). Shell, `apply_patch`, `view_image` and web
  search stay. `--disable` takes effect only after `exec`; placed before it,
  `spawn_agent` stays. On CLI 0.177.3, `--disable multi_agent` no longer removes the v2
  sub-agent tools; `agents.enabled=false` does (16.1K → 12.8K, live calls 2026-12-12).
- Pass the prompt on stdin through a quoted heredoc so the shell expands nothing.
- An xhigh call can run past the 10-minute Bash limit. Start long calls with
  `run_in_background` and read the `-o` file when the task finishes.
- Concurrent calls need distinct `-o` files.
- Pass `-o` through `realpath -m`: inside the Claude sandbox `~` is a symlinked home, and
  Codex rejects a path through it with "Not a directory" (CLI 0.167.0, 2026-11-22).
- Do not pass `-s`. On the host, Codex keeps its own read-only sandbox. Inside the
  Claude sandbox, Codex's bubblewrap cannot nest, so the `codex` wrapper defaults to
  `danger-full-access` there; the outer sandbox still applies.
- If `codex` fails (not installed, not logged in, network), say so and follow the
  skill's fallback for an unavailable Codex.
