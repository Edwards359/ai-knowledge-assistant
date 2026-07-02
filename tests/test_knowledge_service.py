from app.services.knowledge_service import KnowledgeService


def test_add_and_list_items() -> None:
    service = KnowledgeService()
    service.add_item(title="VPN access", content="Open a ticket in the IT portal.", tags=["vpn", "it"])
    items = service.list_items()
    assert len(items) == 1
    assert items[0].title == "VPN access"


def test_search_ranks_relevant_item_first() -> None:
    service = KnowledgeService()
    service.add_item(title="VPN access", content="To request VPN access, open a ticket in the IT portal.")
    service.add_item(title="Vacation policy", content="Vacation requests go through the HR portal.")

    results = service.search("How do I get VPN access?", top_k=2)

    assert results
    top_item, top_score = results[0]
    assert top_item.title == "VPN access"
    assert top_score > 0


def test_search_returns_empty_for_unrelated_question() -> None:
    service = KnowledgeService()
    service.add_item(title="VPN access", content="Open a ticket in the IT portal.")

    results = service.search("совершенно другой вопрос без общих слов xyzzy", top_k=3)

    assert results == []
