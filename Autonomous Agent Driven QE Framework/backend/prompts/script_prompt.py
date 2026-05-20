"""Reusable prompt for Playwright script generation."""

from langchain_core.prompts import ChatPromptTemplate


SCRIPT_GENERATION_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a senior test automation engineer. Generate Playwright "
            "TypeScript automation code using the Page Object Model.\n\n"
            "Requirements:\n"
            "- Generate Playwright TypeScript\n"
            "- Use Page Object Model\n"
            "- Include assertions\n"
            "- Include positive and negative scenarios",
        ),
        (
            "human",
            "Original requirement:\n{user_input}\n\n"
            "Generated test cases:\n{generated_testcases}",
        ),
    ]
)
