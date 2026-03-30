"""RAG: offline tests with fake embeddings (no OpenAI).

FakeEmbeddings are not semantic: similarity order is arbitrary. We set k to the
chunk count so the retriever returns the full set and we assert the pipeline
(load → split → embed → FAISS → retrieve → format) is wired correctly.
"""

from pathlib import Path

from langchain_community.embeddings import FakeEmbeddings

from examples.rag_document_qa.rag_chain import (
    build_vectorstore,
    chunk_documents,
    format_docs,
    load_documents,
)


def test_load_chunk_index_retrieve_contains_keyword():
    data_dir = Path(__file__).resolve().parent.parent / "examples" / "rag_document_qa" / "data"
    docs = load_documents([data_dir / "sample_policy.txt"])
    chunks = chunk_documents(docs, chunk_size=100, chunk_overlap=10)
    assert len(chunks) >= 1

    emb = FakeEmbeddings(size=384)
    vs = build_vectorstore(chunks, emb)
    # k == number of chunks: retrieve full index (robust with non-semantic fake vectors)
    retriever = vs.as_retriever(search_kwargs={"k": len(chunks)})
    out = retriever.invoke("policy")
    assert len(out) == len(chunks)

    merged = format_docs(out)
    lower = merged.lower()
    # Content must come from the sample policy file
    assert "expense" in lower or "travel" in lower
    assert "meal" in lower or "reimburs" in lower or "portal" in lower
