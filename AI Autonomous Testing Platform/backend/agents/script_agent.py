"""Playwright script generation agent powered by ChatOpenAI."""

import logging

from langchain_openai import ChatOpenAI

from backend.models.state import AgentState
from backend.prompts.script_prompt import SCRIPT_GENERATION_PROMPT


logger = logging.getLogger(__name__)

DEFAULT_MODEL = "gpt-4o-mini"


def generate_script(
    state: AgentState,
    *,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.0,
) -> AgentState:
    """Generate Playwright TypeScript automation from test cases.

    Args:
        state: Current LangGraph workflow state.
        model: OpenAI chat model name.
        temperature: Sampling temperature for deterministic generation.

    Returns:
        Partial ``AgentState`` containing the generated Playwright script.
    """
    logger.info("Running Playwright script generation agent.")
    llm = ChatOpenAI(model=model, temperature=temperature)
    chain = SCRIPT_GENERATION_PROMPT | llm
    response = chain.invoke(
        {
            "user_input": state.get("user_input", ""),
            "generated_testcases": state.get("generated_testcases", ""),
        }
    )
    logger.info("Playwright script generation agent completed.")
    return {"generated_script": response.content}
