## 🇷🇺 Обзор для заказчика

**AI Knowledge Assistant** — внутренний AI‑ассистент по базе знаний (статьи, FAQ, политики, инструкции).

- **Для чего:** дать сотрудникам быстрый доступ к ответам по процессам и правилам компании.
- **Что делает:** хранит knowledge items (статьи/FAQ), находит подходящие записи под вопрос и формирует понятный ответ.
- **Где полезен:** HR/IT‑FAQ, onboarding новых сотрудников, операционные инструкции, внутренние сервис‑порталы.
- **Пример кейса:** новый сотрудник спрашивает “как получить VPN‑доступ?” → ассистент находит инструкцию и формирует короткий ответ на человеческом языке.

Ниже в README описаны:
- структура API (управление записями базы знаний + ответы на вопросы),
- архитектура (Knowledge Retrieval → Prompt Layer → Answer),
- возможные интеграции (чат, портал, внутренние инструменты).

---

# AI Knowledge Assistant
_Internal knowledge search and Q&A API_

## Overview
AI Knowledge Assistant is a backend template for an internal knowledge assistant: it stores knowledge items (FAQ, policies, how-tos), retrieves relevant entries, and uses a prompt layer to generate concise answers.

## Business problem
Employees waste time searching for “how things work” inside the company:  
where policies live, how to request access, what the process is for a specific task.

## Solution
This project provides an API that:
- manages a simple knowledge base (knowledge items),
- retrieves relevant items for a question,
- passes them through a prompt layer to generate an answer suitable for internal use.

It is designed as a starting point for an internal knowledge bot or onboarding assistant.

## Key features
- **Knowledge item management** (create + list)
- **Question answering over knowledge items**
- **Prompt layer** tailored to internal knowledge
- **FastAPI API** ready for integration with chatbots or internal tools

## Architecture

```text
User
  ↓
API (FastAPI)
  ↓
Knowledge Retrieval (in-memory matching)
  ↓
Prompt Layer
  ↓
LLM Client (mock or real)
  ↓
Answer
```

## Tech stack
- Python 3.11+
- FastAPI
- Pydantic
- python-dotenv

## API endpoints
- `POST /knowledge/items` — add a knowledge item
- `GET /knowledge/items` — list all items
- `POST /knowledge/ask` — ask a question about the knowledge base
- `GET /health` — health check

## Example request / response

### POST /knowledge/items

```json
{
  "title": "Requesting VPN access",
  "content": "To request VPN access, open a ticket in the IT portal and select VPN Access...",
  "tags": ["vpn", "access", "it"]
}
```

### POST /knowledge/ask

**Request:**

```json
{
  "question": "How do I get VPN access?",
  "top_k": 3
}
```

**Response (example):**

```json
{
  "question": "How do I get VPN access?",
  "answer": "To get VPN access, open a ticket in the IT portal and choose the 'VPN Access' request type...",
  "matched_items": [
    {
      "id": "1",
      "title": "Requesting VPN access",
      "score": 0.91
    }
  ]
}
```

## Use cases
- **Internal company assistant** for day-to-day questions.
- **Onboarding assistant** for new hires.
- **FAQ / policy assistant** for HR, IT, and operations.

## Prompt engineering relevance
The assistant’s tone, level of detail, and reliability are controlled by prompts.  
The `llm_client.py` and knowledge service expose a clear place to evolve prompts as the knowledge base grows.

## Possible integrations
- internal chat (Slack/Teams/Telegram)
- intranet portals
- admin dashboards and help centers

## Project structure

```text
ai-knowledge-assistant/
  app/
    __init__.py
    main.py
    config.py
    schemas.py
    routes.py
    services/
      __init__.py
      knowledge_service.py
      llm_client.py
  data/
    README.md
  .env.example
  .gitignore
  requirements.txt
  README.md
```

## Future improvements
- Switch from in-memory store to a database.
- Add semantic search or a full RAG pipeline.
- Add user/role-specific visibility of knowledge items.
- Add usage metrics and feedback loop for answers.