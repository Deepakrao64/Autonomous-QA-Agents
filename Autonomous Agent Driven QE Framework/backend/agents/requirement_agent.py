"""Requirement analysis agent powered by ChatOpenAI."""

import logging

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from backend.models.state import AgentState


logger = logging.getLogger(__name__)

DEFAULT_MODEL = "gpt-4o-mini"

REQUIREMENT_ANALYSIS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a senior QA requirement analyst. Analyze requirements and "
            "provide:\n\n"
            "- Summary\n"
            "- Ambiguous terms\n"
            "- Missing acceptance criteria\n"
            "- Risks",
        ),
        (
            "human",
            "User input:\n{user_input}\n\nRetrieved context:\n{retrieved_context}",
        ),
    ]
)


def analyze_requirements(
    state: AgentState,
    *,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.0,
) -> AgentState:
    """Analyze requirement text and return the updated graph state.

    Args:
        state: Current LangGraph workflow state.
        model: OpenAI chat model name.
        temperature: Sampling temperature for deterministic analysis.

    Returns:
        Partial ``AgentState`` containing the requirement analysis.
    """
    logger.info("Running requirement analysis agent.")
    llm = ChatOpenAI(model=model, temperature=temperature)
    chain = REQUIREMENT_ANALYSIS_PROMPT | llm
    response = chain.invoke(
        {
            "user_input": state.get("user_input", ""),
            "retrieved_context": state.get("retrieved_context", ""),
        }
    )
    logger.info("Requirement analysis agent completed.")
    return {"requirement_analysis": response.content}
