"""
LLM and Embedding model initialization via Ollama.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from langchain_ollama import ChatOllama, OllamaEmbeddings
from config import OLLAMA_MODEL, EMBEDDING_MODEL, OLLAMA_BASE_URL


def get_llm() -> ChatOllama:
    """Return a ChatOllama instance for text generation."""
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0.3,
    )


def get_embeddings() -> OllamaEmbeddings:
    """Return an OllamaEmbeddings instance for vector operations."""
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL,
    )
