# agent-skills

Agent skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code) and [GitHub Copilot](https://docs.github.com/copilot) (CLI and app).

## Skills

| Skill | What it does |
|---|---|
| [`council`](#council) | Sends a diff, PR, files, plan or idea to several different AI models. They review it independently, check each other's findings anonymously, and a chair writes one verdict. |

## Install

Clone the repo, then link each skill you want into your skills folder (replace `<skill>` with its name, e.g. `council`):

```sh
git clone https://github.com/amoore108/agent-skills.git ~/agent-skills

# Claude Code
mkdir -p ~/.claude/skills
ln -s ~/agent-skills/skills/<skill> ~/.claude/skills/<skill>

# GitHub Copilot
mkdir -p ~/.copilot/skills
ln -s ~/agent-skills/skills/<skill> ~/.copilot/skills/<skill>
```

Run `git -C ~/agent-skills pull` to update. Start a new session to pick up changes.

## `council`

Based on Karpathy's [LLM Council](https://github.com/karpathy/llm-council). Full instructions are in [`SKILL.md`](skills/council/SKILL.md).

```text
/council                          # current branch's diff
/council #123                     # a PR
/council src/components/Header    # files or folders
/council should we move to GraphQL for the mobile API?
/council #123 --light             # skip the critiques
/council #123 focus on accessibility
/council #123 --models <model>,<model>
```

> [!WARNING]
> `council` runs one sub-agent per reviewer (three by default) plus a round of critiques and a chair, so a single run can cost many times more than a normal review. Use `--light` to keep it cheaper.

### Requirements

Install the whole skill directory, including `references/` and `scripts/`. Both hosts need **Python 3.8+** (`python3`, standard library only) for anonymous labels and transcript archiving.

By default the council has one reviewer each from Anthropic, OpenAI and Google. `--models` replaces them with the 2 to 5 models you name. Before sharing private material with another provider or through another service, it asks you to confirm the final reviewers and chair. Unknown visibility counts as private. If confirmation is needed but unavailable, the run stops.

- **GitHub Copilot (CLI or app):** Copilot can start sub-agents on models in your plan.
- **Claude Code:** it can only start Anthropic sub-agents, so other providers' reviewers run through a CLI in the shell. Install at least one:
  - [GitHub Copilot CLI](https://docs.github.com/copilot/how-tos/set-up/install-copilot-cli) (`copilot`), which covers OpenAI and Google models.
  - [Codex CLI](https://github.com/openai/codex) (`codex`), which covers OpenAI models only.

  Codex can't list its models, so with Codex alone the council uses Codex's configured default model as the OpenAI reviewer, unless you name one with `--models`.

  Without either, only Anthropic is available, so the council stops. You can still name two or more Claude models with `--models`, but the skill reports that as a fallback, not a real council.

In the critique round, reviewers check each other's findings but don't rank each other. For code and PRs, they receive only the other reviewers' findings and open questions to reduce token use. For plans and ideas, they receive full reviews. The chair always receives full anonymised reviews.

Reports distinguish independent findings from peer confirmations and discoveries during the critiques. The transcript contains the original reviews and critiques by anonymous label, with a separate `mapping.md` key.

Run the bookkeeping tests from the repository root with `python3 -B -m unittest discover -s tests`.

## Licence

[MIT](LICENSE)
