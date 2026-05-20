"""Requirement ingestion router for supported source types."""

from pathlib import Path
from typing import BinaryIO, Literal, Union

from .normalizer import Requirement, normalize_requirement
from .pdf_loader import PdfInput, load_pdf_text
from .text_loader import load_text


SourceType = Literal["pdf", "text"]
IngestInput = Union[str, Path, BinaryIO]


def ingest_requirement(
    source_type: SourceType,
    source_input: IngestInput,
    *,
    title: str = "",
    description: str = "",
    requirement_id: str | None = None,
) -> Requirement:
    """Route an incoming source to the correct loader and normalize it.

    Args:
        source_type: Type of incoming source. Supported values are ``pdf`` and
            ``text``.
        source_input: PDF path/file-like object or user story text.
        title: Optional requirement title.
        description: Optional requirement description.
        requirement_id: Optional stable ID. A UUID is generated when omitted.

    Returns:
        A normalized requirement object.

    Raises:
        ValueError: If ``source_type`` is unsupported.
        TypeError: If text ingestion receives a non-string value.
    """
    if source_type == "pdf":
        content = load_pdf_text(source_input)  # type: ignore[arg-type]
    elif source_type == "text":
        if not isinstance(source_input, str):
            raise TypeError("Text ingestion requires source_input to be a string.")
        content = load_text(source_input)
    else:
        raise ValueError(f"Unsupported source type: {source_type}")

    return normalize_requirement(
        content=content,
        source=source_type,
        title=title,
        description=description,
        requirement_id=requirement_id,
    )
