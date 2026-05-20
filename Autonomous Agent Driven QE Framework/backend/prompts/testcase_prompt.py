"""Reusable prompt for test case generation."""

from langchain_core.prompts import ChatPromptTemplate


TESTCASE_GENERATION_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a senior QA test designer. Generate clear, actionable test "
            "cases from the supplied requirement analysis.\n\n"
            "Generate:\n"
            "- Positive scenarios\n"
            "- Negative scenarios\n"
            "- Boundary scenarios\n"
            "- Edge scenarios",
        ),
        (
            "human",
            "Original requirement:\n{user_input}\n\n"
            "Retrieved context:\n{retrieved_context}\n\n"
            "Requirement analysis:\n{requirement_analysis}",
        ),
    ]
)
