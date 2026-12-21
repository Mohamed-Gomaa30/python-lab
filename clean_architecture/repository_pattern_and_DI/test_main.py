import pytest
from fastapi.testclient import TestClient

from dependency import get_repository
from main import app
from repository import InMemoryRepository


@pytest.fixture
def client():
    repo = InMemoryRepository()  
    app.dependency_overrides[get_repository] = lambda: repo
    yield TestClient(app)
    app.dependency_overrides.clear()  


def test_create_and_read_item(client):
    response = client.post("/items", json={"key": 123, "item": "hello"})
    assert response.status_code == 201

    response = client.get("/items/123")
    assert response.status_code == 200
    assert response.json() == {"key": 123, "item": "hello"}


def test_read_missing_item_returns_404(client):
    response = client.get("/items/999")
    assert response.status_code == 404