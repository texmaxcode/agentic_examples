"""Run RAG Q&A against bundled sample docs (requires OPENAI_API_KEY)."""

from __future__ import annotations

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from examples.rag_document_qa.rag_chain import retrieve_and_answer


def main() -> None:
    load_dotenv()
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)
    q = "What is the meal reimbursement limit per day when traveling overnight?"
    answer, docs = retrieve_and_answer(q, embeddings=embeddings, llm=llm)
    print("Question:", q)
    print("Answer:\n", answer)
    print("\nRetrieved chunks:", len(docs))


if __name__ == "__main__":
    main()
