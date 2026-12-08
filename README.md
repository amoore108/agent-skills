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

## Licence

[MIT](LICENSE)
