# agent-skills

Agent skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code) and [GitHub Copilot](https://docs.github.com/copilot) (CLI and app).

## Skills

| Skill | What it does |
|---|---|
| [`council`](skills/council/SKILL.md) | Sends a diff, PR, files, plan or idea to several different AI models. They review it independently, rank each other's reviews anonymously, and a chair writes one verdict. Based on Karpathy's [LLM Council](https://github.com/karpathy/llm-council). |

> [!WARNING]
> `council` runs one sub-agent per seat plus a peer-ranking round and a chair, so a single run can cost many times more than a normal review. Use `--light` or fewer seats (`--only`) to keep it cheaper.

## Install

Clone the repo, then link the skills you want into your skills folder:

```sh
git clone https://github.com/amoore108/agent-skills.git ~/agent-skills

# Claude Code
mkdir -p ~/.claude/skills
ln -s ~/agent-skills/skills/council ~/.claude/skills/council

# GitHub Copilot
mkdir -p ~/.copilot/skills
ln -s ~/agent-skills/skills/council ~/.copilot/skills/council
```

Run `git -C ~/agent-skills pull` to update. Then invoke a skill by name, e.g. `/council #123`.

### Requirements for `council`

The council's seats use models from different providers (Anthropic, OpenAI and Google).

- **GitHub Copilot (CLI or app):** nothing extra. Copilot can start sub-agents on any model in your plan.
- **Claude Code:** it can only start Anthropic sub-agents, so other providers' seats run through a CLI in the shell. Install at least one:
  - [GitHub Copilot CLI](https://docs.github.com/copilot/how-tos/set-up/install-copilot-cli) (`copilot`), which covers OpenAI and Google models.
  - [Codex CLI](https://github.com/openai/codex) (`codex`), which covers OpenAI models only.

  Without either, only the Anthropic seat has a model. You can still put Claude models on the other seats with `--models`, but the skill reports that as a fallback, not a real council.

## Licence

[MIT](LICENSE)
