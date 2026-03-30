"""Run the tool-calling agent (requires OPENAI_API_KEY)."""

from __future__ import annotations

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from examples.agent_automation.agent import build_agent_executor


def main() -> None:
    load_dotenv()
    llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)
    ex = build_agent_executor(llm, verbose=True)
    out = ex.invoke({"input": "What is 17 * (23 + 4)? Use the calculator tool."})
    print(out["output"])


if __name__ == "__main__":
    main()
