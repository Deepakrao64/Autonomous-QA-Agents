"""Similarity retrieval utilities for requirement chunks."""

import logging
from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from .vector_store import (
    DEFAULT_COLLECTION_NAME,
    DEFAULT_PERSIST_DIRECTORY,
    create_vector_store,
)


logger = logging.getLogger(__name__)

DEFAULT_TOP_K = 5


def similarity_search(
    query: str,
    *,
    top_k: int = DEFAULT_TOP_K,
    persist_directory: str | Path = DEFAULT_PERSIST_DIRECTORY,
    collection_name: str = DEFAULT_COLLECTION_NAME,
    embedding_function: Embeddings | None = None,
) -> List[Document]:
    """Return the top matching requirement chunks for a query.

    Args:
        query: Natural-language search query.
        top_k: Number of matching chunks to return.
        persist_directory: Directory where Chroma stores persisted data.
        collection_name: Chroma collection name.
        embedding_function: Optional LangChain embeddings implementation.

    Returns:
        Top matching LangChain ``Document`` chunks.
    """
    vector_store = create_vector_store(
        persist_directory=persist_directory,
        collection_name=collection_name,
        embedding_function=embedding_function,
    )
    results = vector_store.similarity_search(query, k=top_k)
    logger.info("Retrieved %s chunks for query.", len(results))
    return results
