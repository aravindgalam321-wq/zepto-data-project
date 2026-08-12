"""
Module 3 - Support Assistant
File: main.py

FastAPI wrapper for the LangGraph support assistant.
"""

from fastapi import FastAPI

from models import AskRequest, AskResponse
from graph import support_graph


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="Zepto Support Assistant",
    version="1.0.0",
    description=(
        "Offline-first Zepto policy support assistant "
        "using LangGraph, ChromaDB, and local embeddings."
    )
)


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/")
def root():
    return {
        "message": "Zepto Support Assistant is running."
    }


# ============================================================
# REQUIRED POST /ask ENDPOINT
# ============================================================

@app.post(
    "/ask",
    response_model=AskResponse
)
def ask(
    request: AskRequest
):
    """
    Process a user query through the LangGraph workflow.
    """

    result = support_graph.invoke(
        {
            "query": request.query
        }
    )

    response = AskResponse(
        answer=result["answer"],
        sources=result.get(
            "sources",
            []
        ),
        confidence=result.get(
            "confidence",
            1.0
        )
    )

    return response


# ============================================================
# LOCAL TEST
# ============================================================

if __name__ == "__main__":

    print(
        "Run the API with:"
    )

    print(
        "uvicorn main:app --host 0.0.0.0 --port 8000"
    )