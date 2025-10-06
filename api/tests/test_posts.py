from __future__ import annotations

from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_health_ok() -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_create_validation() -> None:
    # Missing required fields should 422
    r = client.post("/posts/", json={"title": ""})
    assert r.status_code == 422
