"""API routes: manage knowledge items, ask questions over the knowledge base."""
from __future__ import annotations

from fastapi import APIRouter

from app.schemas import AskRequest, AskResponse, KnowledgeItemIn, KnowledgeItemOut, MatchedItem
from app.services.knowledge_service import knowledge_service
from app.services.llm_client import generate_answer

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/knowledge/items", response_model=KnowledgeItemOut)
def add_knowledge_item(payload: KnowledgeItemIn) -> KnowledgeItemOut:
    item = knowledge_service.add_item(title=payload.title, content=payload.content, tags=payload.tags)
    return KnowledgeItemOut(id=item.id, title=item.title, content=item.content, tags=item.tags)


@router.get("/knowledge/items", response_model=list[KnowledgeItemOut])
def list_knowledge_items() -> list[KnowledgeItemOut]:
    return [
        KnowledgeItemOut(id=item.id, title=item.title, content=item.content, tags=item.tags)
        for item in knowledge_service.list_items()
    ]


@router.post("/knowledge/ask", response_model=AskResponse)
def ask_knowledge_base(payload: AskRequest) -> AskResponse:
    matches = knowledge_service.search(payload.question, top_k=payload.top_k)
    answer = generate_answer(payload.question, [item for item, _score in matches])
    return AskResponse(
        question=payload.question,
        answer=answer,
        matched_items=[
            MatchedItem(id=item.id, title=item.title, score=score) for item, score in matches
        ],
    )
