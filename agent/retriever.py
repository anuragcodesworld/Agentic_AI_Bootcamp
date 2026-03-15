"""
ChromaDB retriever wrappers with metadata filtering support.
Uses ChromaDB's native `where` clause for exact student matching,
falling back to semantic similarity for general queries.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import chromadb
from agent.llm import get_embeddings
from config import CHROMA_PERSIST_DIR, COLLECTIONS, RETRIEVER_K

# Map collection name → metadata field that holds the student name
NAME_FIELD_MAP = {
    "cp_stats": "name",
    "lms_academics": "student_name",
    "fests": "student_name",
    "klsac": "student_name",
}


def filtered_search(
    collection_name: str,
    query: str,
    student_name: str = "",
    k: int = RETRIEVER_K,
) -> list[str]:
    """
    Search a ChromaDB collection with optional student-name filtering.

    - If student_name is set, applies a `where` metadata filter so only
      that student's documents are considered, then ranks by similarity.
    - If student_name is empty, falls back to pure similarity search.

    Returns a list of document text strings.
    """
    embeddings = get_embeddings()
    client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIR)
    collection = client.get_collection(name=collection_name)

    # Embed the query
    query_embedding = embeddings.embed_query(query)

    # Build the where filter
    name_field = NAME_FIELD_MAP.get(collection_name, "name")
    where_filter = None
    if student_name:
        where_filter = {name_field: student_name}

    # Query ChromaDB directly for precise control
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        where=where_filter,
        include=["documents"],
    )

    docs = results["documents"][0] if results["documents"] else []
    return docs


def unfiltered_search(
    collection_name: str,
    query: str,
    k: int = RETRIEVER_K,
) -> list[str]:
    """Pure similarity search without any metadata filters."""
    return filtered_search(
        collection_name=collection_name,
        query=query,
        student_name="",
        k=k,
    )
