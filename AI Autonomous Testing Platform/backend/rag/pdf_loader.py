"""PDF loading utilities for requirement ingestion."""

from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import BinaryIO, Union

from langchain_community.document_loaders import PyPDFLoader


PdfInput = Union[str, Path, BinaryIO]


def load_pdf_text(pdf: PdfInput) -> str:
    """Extract text content from a PDF path or uploaded file-like object.

    Args:
        pdf: A filesystem path or binary file-like object containing PDF data.

    Returns:
        Extracted PDF text joined across all pages.
    """
    if isinstance(pdf, (str, Path)):
        return _load_from_path(Path(pdf))

    with NamedTemporaryFile(suffix=".pdf", delete=True) as temp_file:
        temp_file.write(pdf.read())
        temp_file.flush()
        return _load_from_path(Path(temp_file.name))


def _load_from_path(path: Path) -> str:
    """Load PDF text from a local filesystem path."""
    loader = PyPDFLoader(str(path))
    documents = loader.load()
    return "\n\n".join(document.page_content for document in documents)
