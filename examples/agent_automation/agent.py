"""Build a tool-calling agent (ReAct-style executor with budgets)."""

from __future__ import annotations

from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.language_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate

from examples.agent_automation.tools import calculator, word_count


def build_agent_executor(
    llm: BaseChatModel,
    *,
    max_iterations: int = 6,
    verbose: bool = False,
) -> AgentExecutor:
    tools = [calculator, word_count]
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistant. Use tools when calculations or word counts are needed. "
                "Be concise.",
            ),
            ("user", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ]
    )
    agent = create_tool_calling_agent(llm, tools, prompt)
    return AgentExecutor(
        agent=agent,
        tools=tools,
        max_iterations=max_iterations,
        verbose=verbose,
    )
