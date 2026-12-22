# Runners

Read only the section for your host. Use the same runner rules for reviewers, rankers and the chair.

## GitHub Copilot

- **GitHub Copilot (CLI or app):** use the `task` tool with `agent_type: "explore"` (it has no file-editing tools), `model` set to the seat's resolved model and `reasoning_effort: "high"` (`explore` defaults to low effort). Run all of them in one response so they run in parallel.

## Claude Code

- **Claude Code:** start seats whose runner is the Task tool (Anthropic models) with `subagent_type: "Explore"`, `model` set to the seat's resolved model and `effort: "high"` (leave `effort` out if the tool doesn't have it). If no specific model was resolved or named, use the `opus` alias for the first Anthropic seat and `sonnet` for the second, so they stay on different models. For seats whose runner is a CLI, run it in parallel background shells, using the CLI's read-only options. Write each seat's full prompt to `<run>/io/<stage>-<token>-prompt.md` and use absolute paths throughout, so nothing is written into the repo. Run `copilot` from `<REPO>` if there is one, otherwise from `<run>/shared` (a plan or idea), and run `codex` from `<run>/shared`. Start each one with `timeout 15m` (`gtimeout 15m` if coreutils is installed under that name). Stock macOS has neither, so fall back to `perl -e 'alarm shift; exec @ARGV or die "$!\n"' 900`, which works the same way. This stops a stuck seat even if the session is interrupted. The commands below use `timeout 15m`; substitute whichever you have.
  - `cd <REPO or run/shared> && timeout 15m copilot -p "$(cat <run>/io/<stage>-<token>-prompt.md)" --model <model> -s --no-custom-instructions --add-dir <run>/shared --disallow-temp-dir --deny-tool='shell' --deny-tool='write' > <run>/io/<stage>-<token>.md`. `--disallow-temp-dir` stops it reading the rest of `<run>` (and a `<scratch>` under it), apart from its working folder; `--add-dir` still allows `<run>/shared`. Deny rules beat every allow, so denying `shell` also blocks commands that only look read-only (`git diff --output=<file>` writes a file); the built-in file-reading tools still work, and the diff is already in `<run>/shared`. `--no-custom-instructions` stops it loading `AGENTS.md` and other instruction files from the snapshot, which the target could use to steer the review, and the user's personal instructions. Don't use `--allow-all-tools`, `--trust-folder` or any `shell(...)` allow rules, and don't pass the snapshot to `--add-dir`, which loads a folder's `.github/skills` and `.github/agents` as trusted.
  - `timeout 15m codex exec -m <model> -s read-only -C <run>/shared --skip-git-repo-check -o <run>/io/<stage>-<token>.md "$(cat <run>/io/<stage>-<token>-prompt.md)"`. `-o` saves only the final answer, without Codex's progress output. Running it from `<run>/shared`, which isn't a repository (hence `--skip-git-repo-check`), stops it loading the snapshot's `AGENTS.md` or project configuration; the read-only sandbox still lets it read `<REPO>`.
  - `<stage>` is `stage1`, `stage2` or `stage3`; `<token>` is that attempt's random token (see [Process](../SKILL.md#process)).
  - Before Stage 1, check that each CLI you need is installed (`command -v copilot`, `command -v codex`). If a seat's runner isn't installed, treat the seat as having no model available (see the line-up rules). With Codex's default model, leave out `-m <model>`.

## Limits

Native `explore` and `Explore` agents can still run shell commands. The Copilot CLI rules deny shell and write tools. Codex's read-only sandbox restricts writes, not execution. Keep the instruction not to run target code in every prompt.
