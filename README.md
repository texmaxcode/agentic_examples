# economic_agent

A **collection of runnable examples** of modern agentic-style systems:

| Example | What it shows |
|--------|----------------|
| **RAG (document Q&A)** | Chunking, embeddings, FAISS retrieval, grounded answers |
| **Time series forecast API** | FastAPI, validation, pluggable forecast methods |
| **AI agent / automation** | LangChain tool-calling agent with bounded execution |

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m pytest -q
```

## Run each example

**1 — RAG (needs `OPENAI_API_KEY` for `run.py`)**

```bash
export OPENAI_API_KEY="..."
python3 -m examples.rag_document_qa.run
```

Offline retrieval is covered by tests (fake embeddings).

**2 — Time series API**

```bash
python3 -m uvicorn examples.timeseries_forecast_api.app:app --host 127.0.0.1 --port 8000
# POST /forecast — see examples/timeseries_forecast_api/README.md
```

**3 — Agent (needs `OPENAI_API_KEY`)**

```bash
export OPENAI_API_KEY="..."
python3 -m examples.agent_automation.run
```

## Layout

```
examples/
  rag_document_qa/       # document Q&A over `data/*.txt`
  timeseries_forecast_api/  # FastAPI + forecast helpers
  agent_automation/      # tools + AgentExecutor
tests/                   # offline tests (RAG uses fake embeddings)
docs/README.md           # index and cross-links
```

## Documentation

- [docs/README.md](docs/README.md) — overview and how the examples relate

## Tests

```bash
python3 -m pytest -q
```

RAG tests use **fake embeddings** (no API calls); `retrieve_and_answer` with real OpenAI is exercised via `examples/rag_document_qa/run.py` when you set `OPENAI_API_KEY`.
