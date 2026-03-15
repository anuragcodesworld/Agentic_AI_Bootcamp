"""
LangGraph workflow for the KLU Student AI Agent.
Nodes: classify_query → retrieve_docs → generate_answer
"""

import sys
import os
from typing import TypedDict, Annotated

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from agent.llm import get_llm
from agent.retriever import filtered_search
from agent.prompts import SYSTEM_PROMPT
from config import COLLECTIONS


# ─── State ───────────────────────────────────────────────────────────

class AgentState(TypedDict):
    query: str
    student_name: str
    collection: str
    documents: list[str]
    answer: str
    history: list[dict]


# ─── Nodes ───────────────────────────────────────────────────────────

CLASSIFICATION_PROMPT = """You are a query classifier. Given a user query, classify it into exactly ONE of these categories:
- "cp_stats" — for competitive programming, LeetCode, CodeChef, HackerRank, coding contests, ranks, ratings, problems solved
- "lms_academics" — for courses, subjects, assignments, due dates, academics, grades, Physics, Chemistry, Mathematics, Data Structures, Computer Architecture
- "fests" — for college fests, Samyak, Surabhi, cultural events, technical fests, registrations, event lineup
- "klsac" — for KLSAC, student clubs, club meetings, club assignments, event management

Respond with ONLY the category name, nothing else.

User query: {query}
Category:"""


def classify_query(state: AgentState) -> dict:
    """Classify the user query to determine which collection to search."""
    llm = get_llm()
    query = state["query"]

    response = llm.invoke([HumanMessage(content=CLASSIFICATION_PROMPT.format(query=query))])
    category = response.content.strip().lower().strip('"').strip("'")

    # Validate the category — default to searching all if unrecognised
    valid_collections = set(COLLECTIONS.values())
    if category not in valid_collections:
        # Try to fuzzy-match
        for vc in valid_collections:
            if vc in category or category in vc:
                category = vc
                break
        else:
            category = "cp_stats"  # safe default

    return {"collection": category}


def retrieve_docs(state: AgentState) -> dict:
    """Retrieve top-k documents from the classified collection, filtered by student name."""
    collection = state["collection"]
    query = state["query"]
    student_name = state.get("student_name", "")

    # Use metadata-filtered search for accurate, personalized results
    doc_texts = filtered_search(
        collection_name=collection,
        query=query,
        student_name=student_name,
    )

    return {"documents": doc_texts}


def generate_answer(state: AgentState) -> dict:
    """Generate a final answer using the LLM with retrieved context."""
    llm = get_llm()
    query = state["query"]
    documents = state["documents"]
    history = state.get("history", [])
    student_name = state.get("student_name", "")

    context = "\n\n".join(
        f"[Document {i + 1}] {doc}" for i, doc in enumerate(documents)
    )

    # Build student identity block
    if student_name:
        student_identity = (
            f"## Current Student\n"
            f"You are currently assisting **{student_name}**. "
            f"When they say \"my\", \"mine\", or \"I\", they are referring to {student_name}'s data."
        )
    else:
        student_identity = "## Current Student\nNo specific student identified for this session."

    # Build message list
    messages = [SystemMessage(content=SYSTEM_PROMPT.format(
        context=context,
        student_identity=student_identity,
    ))]

    # Add conversation history
    for msg in history:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        else:
            messages.append(AIMessage(content=msg["content"]))

    # Add current query
    messages.append(HumanMessage(content=query))

    response = llm.invoke(messages)
    return {"answer": response.content}


# ─── Graph ───────────────────────────────────────────────────────────

def build_graph() -> StateGraph:
    """Build and compile the LangGraph workflow."""
    workflow = StateGraph(AgentState)

    workflow.add_node("classify_query", classify_query)
    workflow.add_node("retrieve_docs", retrieve_docs)
    workflow.add_node("generate_answer", generate_answer)

    workflow.set_entry_point("classify_query")
    workflow.add_edge("classify_query", "retrieve_docs")
    workflow.add_edge("retrieve_docs", "generate_answer")
    workflow.add_edge("generate_answer", END)

    return workflow.compile()


# Singleton compiled graph
graph = build_graph()


def run_query(
    query: str,
    history: list[dict] | None = None,
    student_name: str = "",
) -> dict:
    """
    Run a user query through the full pipeline.
    Returns {"answer": str, "collection": str, "documents": list[str]}.
    """
    if history is None:
        history = []

    result = graph.invoke({
        "query": query,
        "student_name": student_name,
        "collection": "",
        "documents": [],
        "answer": "",
        "history": history,
    })

    return {
        "answer": result["answer"],
        "collection": result["collection"],
        "documents": result["documents"],
    }
