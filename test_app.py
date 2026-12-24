from fastapi.testclient import TestClient

from app import app, get_model
from model import ScriptedModel

client = TestClient(app)


def test_catalogue_contract():
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json()["books"][0]["id"] == "book-1"
    assert len(response.json()["books"]) == 6


def test_answers_a_question_with_its_trace():
    response = client.post("/runs", json={"question": "Which book explains retries?"})
    assert response.status_code == 200
    run = response.json()
    assert run["status"] == "completed"
    assert run["answer"]["book_ids"] == ["book-2"]
    assert [step["kind"] for step in run["steps"]] == ["model", "tool", "model"]


def test_rejects_an_empty_question():
    assert client.post("/runs", json={"question": ""}).status_code == 422


def test_model_can_be_replaced():
    app.dependency_overrides[get_model] = lambda: ScriptedModel([RuntimeError("no connection")])
    try:
        run = client.post("/runs", json={"question": "Anything?"}).json()
    finally:
        app.dependency_overrides.clear()
    assert run["status"] == "failed"
