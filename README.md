# agent-skills

Agent skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code) and [GitHub Copilot](https://docs.github.com/copilot) (CLI and app).

## Skills

| Skill | What it does |
|---|---|
| [`council`](#council) | Sends a diff, PR, files, plan or idea to several different AI models. They review it independently, rank each other's reviews anonymously, and a chair writes one verdict. |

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
/council #123 --light             # skip peer ranking
/council #123 --only correctness,security
```

> [!WARNING]
> `council` runs one sub-agent per seat plus a peer-ranking round and a chair, so a single run can cost many times more than a normal review. Use `--light` or fewer seats (`--only`) to keep it cheaper.

### Requirements

The council's seats use models from different providers (Anthropic, OpenAI and Google). For a private repository, it tells you which providers the code will be sent to before it starts.

- **GitHub Copilot (CLI or app):** nothing extra. Copilot can start sub-agents on any model in your plan.
- **Claude Code:** it can only start Anthropic sub-agents, so other providers' seats run through a CLI in the shell. Install at least one:
  - [GitHub Copilot CLI](https://docs.github.com/copilot/how-tos/set-up/install-copilot-cli) (`copilot`), which covers OpenAI and Google models.
  - [Codex CLI](https://github.com/openai/codex) (`codex`), which covers OpenAI models only.

  Codex can't list its models, so with Codex alone the council uses Codex's configured default model for one OpenAI seat. Name a model with `--models` (for example `--models architecture=<model>`) to seat the second.

  Without either, only the Anthropic seats have a model. You can still put Claude models on the other seats with `--models` (they then run as Claude sub-agents), but the skill reports that as a fallback, not a real council.

## Licence

[MIT](LICENSE)
