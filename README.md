# Hound

Hound maps and investigates a local repository. Ingest, the knowledge graph, and search stay on disk. Reasoning is done by the agent that loaded this skill. There is no model API and no API key.

Clone the published repository and run from that checkout:

```bash
git clone https://origin.cursor.com/git/copper-screw/hound-but-for-cursor.git
```

## Add the skill

Open this repository in your agent host. Each host loads the same skill body:

| Host | Path |
| --- | --- |
| Shared body | `skills/hound/SKILL.md` |
| Cursor | `.cursor/skills/hound/SKILL.md` |
| Claude Code | `.claude/skills/hound/SKILL.md` |
| Codex | `.codex/skills/hound/SKILL.md` |
| Antigravity | `.agents/skills/hound/SKILL.md` |

Invoke **hound**, then point it at the repository you want to map.

## Run

From this checkout, with the target repository on disk:

```bash
pip install -r requirements.txt
```

Copy `config.yaml.example` if you want a config file. Every model profile uses `"provider": "host"`. Do not set `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GOOGLE_API_KEY`, or any other provider key.

Ask the host agent to ingest, build the graph, or investigate that repository. When Hound needs a judgment, it writes `.hound/host-request.json` and stops. The host agent writes the structured answer to the request's `response_path`, then runs the same command again. Repeat until the graph or the investigation is finished.

## What stays local

- Ingest walks the repository and stores cards on disk.
- The graph and search read those local files.
- The host agent is the only model. Hound does not call OpenAI, Anthropic, Gemini, or any other remote model.
