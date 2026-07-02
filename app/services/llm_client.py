"""Turns matched knowledge items into a human-readable answer.

Without OPENAI_API_KEY, the answer is built deterministically (extractive,
from the best-matching item) — no network call, safe to run out of the box.
With OPENAI_API_KEY set, the top matches are passed as context to an OpenAI
chat completion for a more natural answer.
"""
from __future__ import annotations

from app.config import settings
from app.services.knowledge_service import KnowledgeItem


def _fallback_answer(question: str, matches: list[KnowledgeItem]) -> str:
    if not matches:
        return (
            "Не нашёл подходящей записи в базе знаний по этому вопросу. "
            "Уточните формулировку или добавьте соответствующую статью через /knowledge/items."
        )
    best = matches[0]
    return f"По записи «{best.title}»: {best.content}"


def generate_answer(question: str, matches: list[KnowledgeItem]) -> str:
    if not settings.openai_api_key:
        return _fallback_answer(question, matches)

    try:
        from openai import OpenAI  # type: ignore[import-not-found]
    except ImportError:
        return _fallback_answer(question, matches)

    context = "\n\n".join(f"### {m.title}\n{m.content}" for m in matches) or "(нет подходящих записей)"
    client = OpenAI(api_key=settings.openai_api_key)
    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {
                "role": "system",
                "content": (
                    "Ты внутренний ассистент по базе знаний компании. Отвечай коротко и по делу, "
                    "используя только приведённый контекст. Если ответа в контексте нет, скажи об этом."
                ),
            },
            {"role": "user", "content": f"Контекст:\n{context}\n\nВопрос: {question}"},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or _fallback_answer(question, matches)
