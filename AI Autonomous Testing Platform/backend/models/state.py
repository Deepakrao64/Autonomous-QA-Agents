"""Shared LangGraph state models."""

from typing import TypedDict


class AgentState(TypedDict, total=False):
    """Workflow state passed between autonomous testing agents."""

    user_input: str
    retrieved_context: str
    requirement_analysis: str
    generated_testcases: str
    generated_script: str
