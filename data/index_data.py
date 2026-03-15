"""
Index synthetic data into ChromaDB collections.
Uses Ollama's nomic-embed-text for embeddings via LangChain.
"""

import sys
import os

# Ensure project root is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from langchain_ollama import OllamaEmbeddings
import chromadb

from config import CHROMA_PERSIST_DIR, EMBEDDING_MODEL, OLLAMA_BASE_URL
from data.generate_data import get_all_data


def index_all_data():
    """Generate and index all synthetic data into ChromaDB."""
    print("Initializing embedding model...")
    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL,
    )

    print(f"Initializing ChromaDB at '{CHROMA_PERSIST_DIR}'...")
    client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIR)

    data = get_all_data()

    for collection_name, docs in data.items():
        print(f"\nIndexing collection '{collection_name}' ({len(docs)} documents)...")

        # Delete existing collection if it exists, then recreate
        try:
            client.delete_collection(name=collection_name)
        except Exception:
            pass
        collection = client.create_collection(name=collection_name)

        # Prepare documents, IDs, and metadata
        texts = [doc["text"] for doc in docs]
        ids = [f"{collection_name}_{i}" for i in range(len(docs))]
        metadatas = [doc["metadata"] for doc in docs]

        # Embed documents in batches
        batch_size = 20
        for start in range(0, len(texts), batch_size):
            end = min(start + batch_size, len(texts))
            batch_texts = texts[start:end]
            batch_ids = ids[start:end]
            batch_meta = metadatas[start:end]

            print(f"  Embedding batch {start // batch_size + 1} "
                  f"({start + 1}–{end} of {len(texts)})...")

            batch_embeddings = embeddings.embed_documents(batch_texts)

            collection.add(
                documents=batch_texts,
                embeddings=batch_embeddings,
                ids=batch_ids,
                metadatas=batch_meta,
            )

        print(f"  ✓ {collection_name}: {collection.count()} documents indexed.")

    print("\n✅ All collections indexed successfully!")

    # Quick verification
    print("\n--- Verification ---")
    for coll_name in data.keys():
        coll = client.get_collection(coll_name)
        print(f"  {coll_name}: {coll.count()} documents")


if __name__ == "__main__":
    index_all_data()
