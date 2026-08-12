"""
Module 3 - Support Assistant
File: models.py

Pydantic request and response models for the FastAPI service.
"""

from typing import List

from pydantic import BaseModel, Field


# ============================================================
# REQUEST MODEL
# ============================================================

class AskRequest(BaseModel):
    query: str = Field(
        ...,
        min_length=1,
        description="User question"
    )


# ============================================================
# RESPONSE MODEL
# ============================================================

class AskResponse(BaseModel):
    answer: str

    sources: List[str]

    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0
    )


# ============================================================
# SIMPLE TEST
# ============================================================

if __name__ == "__main__":

    sample = AskResponse(
        answer="Example answer",
        sources=["doc_01"],
        confidence=1.0
    )

    print(
        sample.model_dump_json(
            indent=2
        )
    )