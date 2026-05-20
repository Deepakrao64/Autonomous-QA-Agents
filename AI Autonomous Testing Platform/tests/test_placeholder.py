from backend.rag.ingest import ingest_requirement


def test_text_ingestion_returns_normalized_requirement():
    requirement = ingest_requirement(
        "text",
        "As a user, I want to log in.",
        title="Login",
        description="Basic login requirement",
        requirement_id="REQ-1",
    )

    assert requirement == {
        "id": "REQ-1",
        "source": "text",
        "title": "Login",
        "description": "Basic login requirement",
        "content": "As a user, I want to log in.",
    }
