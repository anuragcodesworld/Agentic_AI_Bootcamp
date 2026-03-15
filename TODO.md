# KLU Student AI Agent — TODO

> A structured checklist for building an AI-powered campus assistant for KL University students.

---

## Phase 1: Project Setup & Dependencies

- [ ] Initialize project directory structure
- [ ] Create `requirements.txt` with all dependencies
- [ ] Verify Ollama is running locally with `qwen2:0.5b`
- [ ] Verify embedding model (`nomic-embed-text`) is pulled in Ollama
- [ ] Create `.env` / `config.py` for project-level settings

---

## Phase 2: Synthetic Data Generation & ChromaDB Indexing

- [ ] **`data/generate_data.py`** — Write script to produce synthetic student data
  - [ ] Competitive Programming collection (LeetCode, CodeChef, HackerRank)
    - Fields: `name`, `id`, `rank`, `questions_solved`
    - CodeChef extras: `star_rating`, `elo_rating`
  - [ ] LMS (Academic) collection
    - Subjects: Physics, Chemistry, Mathematics, Data Structures, Computer Architecture
    - Each subject: `random(0,4)` assignments with `name` and `due_date`
  - [ ] Fests collection (Samyak / Surabhi)
    - Fields: `upcoming_fest_dates`, `registration_fees`, `event_lineup`
  - [ ] KLSAC collection
    - Fields: `upcoming_meetings`, `club_assignments`, `event_management_stats`
- [ ] **`data/index_data.py`** — Ingest generated data into ChromaDB collections
  - [ ] Create separate collections: `cp_stats`, `lms_academics`, `fests`, `klsac`
  - [ ] Use `nomic-embed-text` (via Ollama) for embeddings
  - [ ] Verify indexing with sample queries

---

## Phase 3: Core AI Agent & System Prompt

- [ ] **`agent/prompts.py`** — Define system prompt
  - [ ] Role: KLU academic & campus-life assistant
  - [ ] Constraints: answer only from retrieved context, no hallucination
  - [ ] Tone & format guidelines
- [ ] **`agent/llm.py`** — Initialize Ollama LLM (`qwen2:0.5b`) via LangChain

---

## Phase 4: RAG Pipeline & LangGraph Routing

- [ ] **`agent/retriever.py`** — Build ChromaDB retriever (k=3)
  - [ ] Load each collection and wrap in LangChain retriever
- [ ] **`agent/graph.py`** — Implement LangGraph workflow
  - [ ] Query classification node (route to correct collection)
  - [ ] Retrieval node (fetch top-3 docs from chosen collection)
  - [ ] Generation node (synthesize answer via LLM + context)
  - [ ] Conversational memory / state management
- [ ] End-to-end test: query → route → retrieve → respond

---

## Phase 5: FastAPI Backend

- [ ] **`server/main.py`** — FastAPI app setup
- [ ] **`/chat` endpoint** — Accept query, run LangGraph pipeline, return response
- [ ] **`/history` endpoint** — Return session conversation history
- [ ] Add CORS middleware for future frontend use
- [ ] Test endpoints with `curl` / Swagger UI

---

## Phase 6: Documentation & README

- [ ] **`README.md`** — Comprehensive setup guide
  - [ ] Prerequisites (Python 3.10+, Ollama, Arch/Manjaro notes)
  - [ ] Install steps (`pip install -r requirements.txt`)
  - [ ] Ollama model pull commands
  - [ ] Data generation & indexing commands
  - [ ] Running the server
  - [ ] Example API usage (curl snippets)
- [ ] Final review & cleanup
