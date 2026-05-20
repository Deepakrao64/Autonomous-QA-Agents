"""Normalize ingested requirement sources into a shared schema."""

from typing import Dict, TypedDict
from uuid import uuid4


class Requirement(TypedDict):
    """Canonical requirement object used by the ingestion pipeline."""

    id: str
    source: str
    title: str
    description: str
    content: str


def normalize_requirement(
    *,
    content: str,
    source: str,
    title: str = "",
    description: str = "",
    requirement_id: str | None = None,
) -> Requirement:
    """Convert source content into the canonical requirement schema.

    Args:
        content: Extracted requirement text.
        source: Source type or origin, such as ``pdf`` or ``text``.
        title: Optional title for the requirement.
        description: Optional short description.
        requirement_id: Optional stable ID. A UUID is generated when omitted.

    Returns:
        A normalized requirement dictionary.
    """
    return {
        "id": requirement_id or str(uuid4()),
        "source": source,
        "title": title.strip(),
        "description": description.strip(),
        "content": content.strip(),
    }


def requirement_to_dict(requirement: Requirement) -> Dict[str, str]:
    """Convert a typed requirement object to a plain dictionary."""
    return dict(requirement)
