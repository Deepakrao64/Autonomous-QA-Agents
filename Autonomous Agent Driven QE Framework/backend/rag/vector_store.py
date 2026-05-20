"""Chroma vector store utilities for requirement chunks."""

import logging
from pathlib import Path
from typing import Iterable, List

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from .embeddings import get_embeddings


logger = logging.getLogger(__name__)

DEFAULT_COLLECTION_NAME = "requirements"
DEFAULT_PERSIST_DIRECTORY = Path(__file__).resolve().parents[2] / "data" / "chroma"


def create_vector_store(
    *,
    persist_directory: str | Path = DEFAULT_PERSIST_DIRECTORY,
    collection_name: str = DEFAULT_COLLECTION_NAME,
    embedding_function: Embeddings | None = None,
) -> Chroma:
    """Create or connect to a persistent Chroma vector database.

    Args:
        persist_directory: Directory where Chroma stores persisted data.
        collection_name: Chroma collection name.
        embedding_function: Optional LangChain embeddings implementation.

    Returns:
        Configured Chroma vector store.
    """
    persist_path = Path(persist_directory)
    persist_path.mkdir(parents=True, exist_ok=True)
    logger.info(
        "Creating Chroma vector store at %s with collection '%s'.",
        persist_path,
        collection_name,
    )
    return Chroma(
        collection_name=collection_name,
        embedding_function=embedding_function or get_embeddings(),
        persist_directory=str(persist_path),
    )


def add_chunks(
    chunks: Iterable[Document],
    *,
    persist_directory: str | Path = DEFAULT_PERSIST_DIRECTORY,
    collection_name: str = DEFAULT_COLLECTION_NAME,
    embedding_function: Embeddings | None = None,
) -> List[str]:
    """Store chunked documents in Chroma with their metadata.

    Args:
        chunks: LangChain documents containing page content and metadata.
        persist_directory: Directory where Chroma stores persisted data.
        collection_name: Chroma collection name.
        embedding_function: Optional LangChain embeddings implementation.

    Returns:
        Chroma IDs for the stored chunks.
    """
    chunk_list = list(chunks)
    vector_store = create_vector_store(
        persist_directory=persist_directory,
        collection_name=collection_name,
        embedding_function=embedding_function,
    )
    ids = vector_store.add_documents(chunk_list)
    logger.info("Stored %s chunks in Chroma.", len(ids))
    return ids
