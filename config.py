"""
Central configuration for the KLU Student AI Agent.
"""

# Ollama model settings
OLLAMA_MODEL = "gemma2:2b"
EMBEDDING_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://localhost:11434"

# ChromaDB settings
CHROMA_PERSIST_DIR = "./chroma_db"

# Collection names
COLLECTIONS = {
    "cp": "cp_stats",
    "lms": "lms_academics",
    "fests": "fests",
    "klsac": "klsac",
}

# Retriever settings
RETRIEVER_K = 3
