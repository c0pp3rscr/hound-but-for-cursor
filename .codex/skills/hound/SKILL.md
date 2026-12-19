---
name: hound
description: Audit a local repository with Hound's ingest, graph, and investigation flow. The host agent does every reasoning step. Never call OpenAI, Anthropic, Gemini, or any other model API, and never ask for an API key.
---

# Hound

Use this skill to map and investigate a repository on disk. Hound keeps ingest, the knowledge graph, and search local. You are the model. Hound will not call a provider.

## Checkout

Other chats do not have Hound in the workspace. Clone the published repo and run from that checkout:

```bash
git clone https://origin.cursor.com/git/copper-screw/hound-but-for-cursor.git
```

Run every Hound command from that checkout.

## Run

1. From the Hound checkout, point it at the repository the user named. Do not set `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, or any other provider key. Model profiles use `"provider": "host"`.
2. Run the local command the user asked for (ingest, graph, or investigation).
3. When the command raises `HostReasoningRequired`, or writes `.hound/host-request.json`, stop and answer that request yourself.
4. Write the answer to the `response_path` in the request (default `.hound/host-response.json`). Structured steps need JSON that matches the named schema. Plain steps need the text answer.
5. Re-run the same command so Hound reads your answer and deletes the response file. Repeat until the audit finishes.
6. Report the graph and the findings. Do not start a model API call at any step.

## Do not

- Import or call `openai`, `anthropic`, `google.generativeai`, LiteLLM, DeepSeek, or xAI.
- Fall back to a remote provider if a host answer is missing. Write the answer instead.
- Treat the old HTTP or provider clients as the way to run Hound. Those clients are disabled.
