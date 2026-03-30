# Example: RAG system (document Q&A)

This example shows a **retrieval-augmented generation** pipeline over your own text files.

## Patterns illustrated

- **Chunking** with overlap (`RecursiveCharacterTextSplitter`)
- **Embeddings + vector store** (FAISS; swappable)
- **Retriever** (top-k similarity)
- **Grounded answering** (prompt restricts answers to retrieved context + chunk citations)

## Layout

- `data/` — place `.txt` (or extend loaders for PDF/Markdown) documents here
- `rag_chain.py` — load → split → index → retrieve → answer

## Run (needs OpenAI)

```bash
export OPENAI_API_KEY="..."
python3 -m examples.rag_document_qa.run
```

## Customize

- Add more files under `data/` and pass `paths=[Path("data/a.txt"), ...]` into `retrieve_and_answer` (extend `load_documents` if needed).
