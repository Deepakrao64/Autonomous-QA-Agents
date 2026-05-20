"""Embedding model configuration for the RAG pipeline."""

import logging

from langchain_openai import OpenAIEmbeddings


logger = logging.getLogger(__name__)

DEFAULT_EMBEDDING_MODEL = "text-embedding-3-small"


def get_embeddings(model: str = DEFAULT_EMBEDDING_MODEL) -> OpenAIEmbeddings:
    """Create the OpenAI embeddings client used by Chroma.

    Args:
        model: OpenAI embedding model name.

    Returns:
        Configured ``OpenAIEmbeddings`` instance.
    """
    logger.info("Configuring OpenAI embeddings model: %s", model)
    return OpenAIEmbeddings(model=model)
