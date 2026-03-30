"""RAG pipeline: chunk → vector store → retrieve → answer with grounded context."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter

if TYPE_CHECKING:
    from langchain_community.vectorstores import VectorStore

DEFAULT_DATA = Path(__file__).resolve().parent / "data" / "sample_policy.txt"

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You answer using ONLY the provided context. If the answer is not in the context, "
            "say you do not have enough information. Reference chunk indices like [0], [1] when citing.",
        ),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)


def load_documents(paths: list[Path] | None = None) -> list[Document]:
    paths = paths or [DEFAULT_DATA]
    docs: list[Document] = []
    for p in paths:
        text = p.read_text(encoding="utf-8")
        docs.append(Document(page_content=text, metadata={"source": str(p)}))
    return docs


def chunk_documents(
    documents: list[Document],
    *,
    chunk_size: int = 400,
    chunk_overlap: int = 80,
) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(documents)


def build_vectorstore(
    chunks: list[Document],
    embeddings: Embeddings,
) -> "VectorStore":
    from langchain_community.vectorstores import FAISS

    return FAISS.from_documents(chunks, embeddings)


def format_docs(docs: list[Document]) -> str:
    parts: list[str] = []
    for i, d in enumerate(docs):
        src = d.metadata.get("source", "unknown")
        parts.append(f"[{i}] (source: {src})\n{d.page_content}")
    return "\n\n".join(parts)


def retrieve_and_answer(
    question: str,
    *,
    embeddings: Embeddings,
    llm: BaseChatModel,
    paths: list[Path] | None = None,
    k: int = 4,
) -> tuple[str, list[Document]]:
    """Load documents, index, retrieve top-k chunks, generate an answer."""
    raw = load_documents(paths)
    chunks = chunk_documents(raw)
    vs = build_vectorstore(chunks, embeddings)
    retriever = vs.as_retriever(search_kwargs={"k": k})
    docs = retriever.invoke(question)
    chain = RAG_PROMPT | llm | StrOutputParser()
    answer = chain.invoke({"context": format_docs(docs), "question": question})
    return answer, docs
