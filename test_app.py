from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_catalogue_contract():
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json()["books"][0]["id"] == "book-1"
    assert len(response.json()["books"]) == 2

def test_routes_and_methods():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/missing").status_code == 404
    assert client.post("/books").status_code == 405
