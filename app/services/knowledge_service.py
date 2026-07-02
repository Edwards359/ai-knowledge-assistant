"""In-memory knowledge base: store items, retrieve the most relevant ones for a question.

Deterministic keyword-overlap scoring — no embeddings, no external calls. Good
enough for a small internal FAQ/knowledge base; swap for real semantic search
(see README "Future improvements") once the knowledge base grows.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from uuid import uuid4

_WORD_RE = re.compile(r"[\wа-яё]+", re.IGNORECASE)


def _tokenize(text: str) -> set[str]:
    return {w.lower() for w in _WORD_RE.findall(text)}


@dataclass
class KnowledgeItem:
    id: str
    title: str
    content: str
    tags: list[str] = field(default_factory=list)


class KnowledgeService:
    def __init__(self) -> None:
        self._items: dict[str, KnowledgeItem] = {}

    def add_item(self, *, title: str, content: str, tags: list[str] | None = None) -> KnowledgeItem:
        item = KnowledgeItem(id=uuid4().hex[:8], title=title, content=content, tags=tags or [])
        self._items[item.id] = item
        return item

    def list_items(self) -> list[KnowledgeItem]:
        return list(self._items.values())

    def search(self, question: str, *, top_k: int = 3) -> list[tuple[KnowledgeItem, float]]:
        """Score every item by word overlap with the question; return the top matches."""
        question_words = _tokenize(question)
        if not question_words:
            return []
        scored: list[tuple[KnowledgeItem, float]] = []
        for item in self._items.values():
            item_words = _tokenize(f"{item.title} {item.content} {' '.join(item.tags)}")
            if not item_words:
                continue
            overlap = question_words & item_words
            score = len(overlap) / len(question_words)
            if score > 0:
                scored.append((item, round(score, 4)))
        scored.sort(key=lambda pair: pair[1], reverse=True)
        return scored[:top_k]


# Module-level singleton: fine for a single-process demo/prototype. A real
# deployment would back this with a database (see data/README.md).
knowledge_service = KnowledgeService()
