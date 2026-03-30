# Documentation index

This repo is organized as **three independent examples** under `examples/`. Each folder has its own `README.md` with run instructions and design notes.

## Examples

1. **[RAG — document Q&A](../examples/rag_document_qa/README.md)**  
   Load text → split into chunks → embed → store in FAISS → retrieve top-k → answer with a prompt that **only uses retrieved context**.  
   Use this as a template for internal knowledge bases, policies, and long documents.

2. **[Time series forecasting API](../examples/timeseries_forecast_api/README.md)**  
   A small **FastAPI** service: `POST /forecast` with historical `values`, `horizon`, and `method`.  
   Swap `forecast.py` for Prophet, ARIMA, or your own model while keeping the HTTP contract.

3. **[AI agent / automation](../examples/agent_automation/README.md)**  
   A **tool-calling agent** (calculator, word count) with `max_iterations` to cap loops.  
   Extend with HTTP tools (e.g. call your own forecast API), databases, or workflow steps.

## How they fit together

- **RAG** answers questions from *documents* you control.  
- The **forecast API** is a *deterministic sidecar* you can expose to users or to an agent.  
- The **agent** orchestrates tools; in production you add guardrails, tracing, and human approval for risky actions.

## Tests

From the repo root (with venv activated):

```bash
python3 -m pytest -q
```

RAG tests use **fake embeddings** so CI does not call OpenAI. Fake vectors are not semantically meaningful, so those tests assert the pipeline (chunk → index → retrieve → format) rather than ranking quality. For real retrieval quality, use `OPENAI_API_KEY` and `examples/rag_document_qa/run.py`.
