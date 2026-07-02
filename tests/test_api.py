from fastapi.testclient import TestClient

from app.main import app
from app.services.knowledge_service import knowledge_service


def _reset_store() -> None:
    knowledge_service._items.clear()


def test_health() -> None:
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_add_list_and_ask_flow() -> None:
    _reset_store()
    client = TestClient(app)

    created = client.post(
        "/knowledge/items",
        json={
            "title": "Requesting VPN access",
            "content": "To request VPN access, open a ticket in the IT portal and select VPN Access.",
            "tags": ["vpn", "access", "it"],
        },
    )
    assert created.status_code == 200
    item_id = created.json()["id"]

    listed = client.get("/knowledge/items")
    assert listed.status_code == 200
    assert any(item["id"] == item_id for item in listed.json())

    asked = client.post("/knowledge/ask", json={"question": "How do I get VPN access?", "top_k": 3})
    assert asked.status_code == 200
    body = asked.json()
    assert body["matched_items"]
    assert body["matched_items"][0]["id"] == item_id
    assert "VPN" in body["answer"] or "vpn" in body["answer"].lower()


def test_ask_without_matches_returns_fallback_message() -> None:
    _reset_store()
    client = TestClient(app)
    response = client.post("/knowledge/ask", json={"question": "нет ни одной похожей записи xyzzy"})
    assert response.status_code == 200
    assert response.json()["matched_items"] == []
