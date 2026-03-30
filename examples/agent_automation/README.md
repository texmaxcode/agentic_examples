# Example: AI agent / automation system

A **tool-calling agent** using LangChain: the model decides when to invoke deterministic tools (calculator, word count) within a bounded loop.

## Patterns illustrated

- **Tool use / function calling** — structured actions with guardrails on inputs
- **Agent executor** — max iterations to prevent runaway loops
- **Separation of concerns** — `tools.py` (capabilities) vs `agent.py` (orchestration)

## Run (needs OpenAI)

```bash
export OPENAI_API_KEY="..."
python3 -m examples.agent_automation.run
```

## Extend

- Add tools that call your **Time Series API** (`httpx` POST to `/forecast`) or internal DBs.
- Add **human-in-the-loop** approval before destructive tools (see your org’s policies).
