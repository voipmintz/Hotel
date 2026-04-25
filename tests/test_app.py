from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_rooms() -> None:
    response = client.get("/rooms")
    assert response.status_code == 200
    body = response.json()
    assert len(body) >= 2
    assert {"id", "name", "capacity", "price_per_night"}.issubset(body[0].keys())


def test_create_room() -> None:
    payload = {"id": 99, "name": "Family Suite", "capacity": 4, "price_per_night": 249.0}
    response = client.post("/rooms", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] == 99
