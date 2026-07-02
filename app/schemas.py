"""Pydantic request/response models for the knowledge assistant API."""
from __future__ import annotations

from pydantic import BaseModel, Field


class KnowledgeItemIn(BaseModel):
    title: str = Field(..., min_length=1)
    content: str = Field(..., min_length=1)
    tags: list[str] = Field(default_factory=list)


class KnowledgeItemOut(BaseModel):
    id: str
    title: str
    content: str
    tags: list[str]


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1)
    top_k: int = Field(default=3, ge=1, le=10)


class MatchedItem(BaseModel):
    id: str
    title: str
    score: float


class AskResponse(BaseModel):
    question: str
    answer: str
    matched_items: list[MatchedItem]
