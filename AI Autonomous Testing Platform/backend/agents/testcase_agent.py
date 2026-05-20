"""Test case generation agent powered by ChatOpenAI."""

import logging

from langchain_openai import ChatOpenAI

from backend.models.state import AgentState
from backend.prompts.testcase_prompt import TESTCASE_GENERATION_PROMPT


logger = logging.getLogger(__name__)

DEFAULT_MODEL = "gpt-4o-mini"


def generate_testcases(
    state: AgentState,
    *,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.0,
) -> AgentState:
    """Generate test cases from requirement analysis and update graph state.

    Args:
        state: Current LangGraph workflow state.
        model: OpenAI chat model name.
        temperature: Sampling temperature for deterministic generation.

    Returns:
        Partial ``AgentState`` containing generated test cases.
    """
    logger.info("Running test case generation agent.")
    llm = ChatOpenAI(model=model, temperature=temperature)
    chain = TESTCASE_GENERATION_PROMPT | llm
    response = chain.invoke(
        {
            "user_input": state.get("user_input", ""),
            "retrieved_context": state.get("retrieved_context", ""),
            "requirement_analysis": state.get("requirement_analysis", ""),
        }
    )
    logger.info("Test case generation agent completed.")
    return {"generated_testcases": response.content}
