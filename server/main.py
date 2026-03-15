"""
FastAPI server for the KLU Student AI Agent.
Endpoints: /chat, /history, /admin
"""

import sys
import os
import json
from collections import defaultdict

# Ensure project root is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import chromadb
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent.graph import run_query
from config import CHROMA_PERSIST_DIR, COLLECTIONS
from data.generate_data import STUDENT_NAMES


# ─── App ─────────────────────────────────────────────────────────────

app = FastAPI(
    title="KLU Student AI Agent",
    description="AI-powered assistant for KL University students — "
                "query academic data, CP stats, fest info, and KLSAC activities.",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── In-memory session store ─────────────────────────────────────────
# Maps session_id → {"student_name": str, "history": list[dict]}

sessions: dict[str, dict] = {}


def get_or_create_session(session_id: str) -> dict:
    if session_id not in sessions:
        sessions[session_id] = {"student_name": "", "history": []}
    return sessions[session_id]


# ─── Schemas ─────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    session_id: str
    student_name: str


class ChatRequest(BaseModel):
    query: str
    session_id: str = "default"
    student_name: str = ""


class ChatResponse(BaseModel):
    answer: str
    collection: str
    sources: list[str]
    session_id: str
    student_name: str


class HistoryResponse(BaseModel):
    session_id: str
    student_name: str
    history: list[dict]


class StudentSummary(BaseModel):
    name: str
    cp: list[dict]
    academics: list[dict]
    fests: list[dict]
    klsac: list[dict]


class AdminResponse(BaseModel):
    total_students: int
    students: list[StudentSummary]


# ─── Endpoints ───────────────────────────────────────────────────────

@app.post("/register")
async def register(request: RegisterRequest):
    """
    Register a student name to a session_id for personalized responses.
    """
    # Validate student name exists in our data
    matched = None
    for name in STUDENT_NAMES:
        if name.lower() == request.student_name.lower():
            matched = name
            break

    if not matched:
        raise HTTPException(
            status_code=404,
            detail=f"Student '{request.student_name}' not found. "
                   f"Available students: {', '.join(STUDENT_NAMES)}",
        )

    session = get_or_create_session(request.session_id)
    session["student_name"] = matched

    return {
        "message": f"Session '{request.session_id}' registered to {matched}.",
        "session_id": request.session_id,
        "student_name": matched,
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Accept a user query, run it through the LangGraph/RAG pipeline,
    and return the agent's personalized response.
    """
    session = get_or_create_session(request.session_id)

    # Use student_name from request body (most reliable),
    # fall back to session store
    student_name = request.student_name or session["student_name"]

    # If we got a name from the request, persist it to the session too
    if request.student_name and not session["student_name"]:
        # Validate and store
        for name in STUDENT_NAMES:
            if name.lower() == request.student_name.lower():
                session["student_name"] = name
                student_name = name
                break

    history = session["history"]

    result = run_query(
        query=request.query,
        history=history,
        student_name=student_name,
    )

    # Update session history
    session["history"].append({"role": "user", "content": request.query})
    session["history"].append({"role": "assistant", "content": result["answer"]})

    return ChatResponse(
        answer=result["answer"],
        collection=result["collection"],
        sources=result["documents"],
        session_id=request.session_id,
        student_name=student_name if student_name else "(not registered)",
    )


@app.get("/history", response_model=HistoryResponse)
async def get_history(session_id: str = "default"):
    """Retrieve conversational memory for the given session."""
    session = get_or_create_session(session_id)
    return HistoryResponse(
        session_id=session_id,
        student_name=session["student_name"] if session["student_name"] else "(not registered)",
        history=session["history"],
    )


@app.get("/admin", response_model=AdminResponse)
async def admin_panel():
    """
    Admin endpoint: returns all students and their aggregated data
    across all ChromaDB collections.
    """
    client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIR)

    # Fetch all documents from each collection
    all_data: dict[str, dict[str, list[dict]]] = {
        name: {} for name in STUDENT_NAMES
    }

    # --- CP Stats ---
    try:
        cp_col = client.get_collection(COLLECTIONS["cp"])
        cp_results = cp_col.get(include=["documents", "metadatas"])
        for doc, meta in zip(cp_results["documents"], cp_results["metadatas"]):
            name = meta.get("name", "")
            if name in all_data:
                all_data[name].setdefault("cp", []).append({
                    "platform": meta.get("platform", ""),
                    "rank": meta.get("rank", ""),
                    "questions_solved": meta.get("questions_solved", ""),
                    "star_rating": meta.get("star_rating", ""),
                    "elo_rating": meta.get("elo_rating", ""),
                    "summary": doc,
                })
    except Exception:
        pass

    # --- LMS Academics ---
    try:
        lms_col = client.get_collection(COLLECTIONS["lms"])
        lms_results = lms_col.get(include=["documents", "metadatas"])
        for doc, meta in zip(lms_results["documents"], lms_results["metadatas"]):
            name = meta.get("student_name", "")
            if name in all_data:
                assignments = meta.get("assignments", "[]")
                if isinstance(assignments, str):
                    assignments = json.loads(assignments)
                all_data[name].setdefault("academics", []).append({
                    "subject": meta.get("subject", ""),
                    "num_assignments": meta.get("num_assignments", 0),
                    "assignments": assignments,
                    "summary": doc,
                })
    except Exception:
        pass

    # --- Fests ---
    try:
        fest_col = client.get_collection(COLLECTIONS["fests"])
        fest_results = fest_col.get(include=["documents", "metadatas"])
        for doc, meta in zip(fest_results["documents"], fest_results["metadatas"]):
            name = meta.get("student_name", "")
            if name and name in all_data:
                events = meta.get("registered_events", "[]")
                if isinstance(events, str):
                    events = json.loads(events)
                all_data[name].setdefault("fests", []).append({
                    "fest_name": meta.get("fest_name", ""),
                    "registered_events": events,
                    "summary": doc,
                })
    except Exception:
        pass

    # --- KLSAC ---
    try:
        klsac_col = client.get_collection(COLLECTIONS["klsac"])
        klsac_results = klsac_col.get(include=["documents", "metadatas"])
        for doc, meta in zip(klsac_results["documents"], klsac_results["metadatas"]):
            name = meta.get("student_name", "")
            if name and name in all_data:
                clubs = meta.get("club_assignments", "[]")
                if isinstance(clubs, str):
                    clubs = json.loads(clubs)
                all_data[name].setdefault("klsac", []).append({
                    "club_assignments": clubs,
                    "num_clubs": meta.get("num_clubs", 0),
                    "summary": doc,
                })
    except Exception:
        pass

    # Build response
    students = []
    for name in STUDENT_NAMES:
        data = all_data[name]
        students.append(StudentSummary(
            name=name,
            cp=data.get("cp", []),
            academics=data.get("academics", []),
            fests=data.get("fests", []),
            klsac=data.get("klsac", []),
        ))

    return AdminResponse(
        total_students=len(students),
        students=students,
    )


@app.get("/students")
async def list_students():
    """List all available student names."""
    return {"students": STUDENT_NAMES, "total": len(STUDENT_NAMES)}


@app.get("/")
async def root():
    return {
        "message": "KLU Student AI Agent is running!",
        "docs": "/docs",
        "endpoints": ["/register", "/chat", "/history", "/admin", "/students"],
    }
