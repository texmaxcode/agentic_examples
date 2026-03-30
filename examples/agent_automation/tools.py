"""Tools the agent can call — keep them small, typed, and testable."""

from __future__ import annotations

import re

from langchain_core.tools import tool


@tool
def calculator(expression: str) -> str:
    """Evaluate a safe arithmetic expression (digits, + - * / . parentheses)."""
    allowed = set("0123456789+-*/(). %")
    if any(ch not in allowed for ch in expression):
        raise ValueError("Unsupported characters in expression.")
    return str(eval(expression, {"__builtins__": {}}, {}))


@tool
def word_count(text: str) -> int:
    """Return number of whitespace-separated words."""
    return len(text.split())


def summarize_text_stub(text: str, max_sentences: int = 2) -> str:
    """Deterministic stub summarizer (no LLM) for tests and offline demos."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    sentences = [p for p in parts if p]
    return " ".join(sentences[:max_sentences])
