# KLU Student AI Agent 🎓

An AI-powered campus assistant for **KL University** students to query academic data, competitive programming stats, fest information, and KLSAC club activities — powered by a RAG pipeline with LangChain, LangGraph, ChromaDB, and Ollama.

---

## Architecture

```
User Query
    │
    ▼
┌──────────────┐     ┌──────────────────┐     ┌──────────────────┐
│ classify_query│ ──▸ │  retrieve_docs   │ ──▸ │ generate_answer  │
│  (LLM router) │     │ (ChromaDB, k=3)  │     │ (LLM + context)  │
└──────────────┘     └──────────────────┘     └──────────────────┘
                                                       │
                                                       ▼
                                                   Response
```

**Collections:**
| Collection | Data |
|---|---|
| `cp_stats` | LeetCode, CodeChef, HackerRank profiles |
| `lms_academics` | Subjects, assignments, due dates |
| `fests` | Samyak & Surabhi fest details |
| `klsac` | Club meetings, assignments, event stats |

---

## Prerequisites

- **Python 3.10+**
- **Ollama** (installed and running)
- **Linux** (tested on Manjaro/Arch)

### Install Ollama (Arch/Manjaro)

```bash
# From the official install script
curl -fsSL https://ollama.com/install.sh | sh

# Or via AUR
yay -S ollama
```

### Pull Required Models

```bash
ollama pull qwen2:0.5b
ollama pull nomic-embed-text
```

Verify they are available:

```bash
ollama list
# Should show qwen2:0.5b and nomic-embed-text
```

---

## Setup

### 1. Clone & Enter the Project

```bash
cd Final_Project
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate & Index Synthetic Data

```bash
# Generate the data (preview counts)
python data/generate_data.py

# Index into ChromaDB (requires Ollama running)
python data/index_data.py
```

### 5. Start the Server

```bash
uvicorn server.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`. Swagger docs at `http://localhost:8000/docs`.

---

## API Usage

### `POST /chat` — Ask a Question

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "What is Aarav Sharma'\''s CodeChef star rating?", "session_id": "s1"}'
```

**Response:**
```json
{
  "answer": "According to the CP records, Aarav Sharma is a 3-star coder on CodeChef...",
  "collection": "cp_stats",
  "sources": ["...", "...", "..."],
  "session_id": "s1"
}
```

### `GET /history` — Retrieve Session History

```bash
curl "http://localhost:8000/history?session_id=s1"
```

---

## Project Structure

```
Final_Project/
├── README.md
├── TODO.md
├── requirements.txt
├── config.py                # Central settings
├── data/
│   ├── generate_data.py     # Synthetic data generation
│   └── index_data.py        # ChromaDB ingestion
├── agent/
│   ├── prompts.py           # System prompt
│   ├── llm.py               # Ollama LLM & embedding init
│   ├── retriever.py         # ChromaDB retriever wrappers
│   └── graph.py             # LangGraph workflow
└── server/
    └── main.py              # FastAPI endpoints
```

---

## Troubleshooting

| Issue | Fix |
|---|---|
| `Connection refused` on Ollama | Run `ollama serve` in a separate terminal |
| `Model not found` | Run `ollama pull qwen2:0.5b` and `ollama pull nomic-embed-text` |
| Empty ChromaDB results | Re-run `python data/index_data.py` |
| Port 8000 in use | Use `--port 8001` with uvicorn |

---

## Tech Stack

- **LangChain** + **LangGraph** — Agentic RAG orchestration
- **Ollama** (`qwen2:0.5b`) — Local LLM inference
- **ChromaDB** — Vector store with `nomic-embed-text` embeddings
- **FastAPI** — HTTP API server
