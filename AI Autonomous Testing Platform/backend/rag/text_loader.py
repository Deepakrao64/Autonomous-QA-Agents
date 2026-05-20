"""Plain-text loading utilities for requirement ingestion."""


def load_text(user_story: str) -> str:
    """Return normalized raw text from a user story input.

    Args:
        user_story: User story or requirement text supplied by the user.

    Returns:
        Trimmed text content.
    """
    return user_story.strip()
