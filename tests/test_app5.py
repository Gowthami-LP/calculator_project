from fastapi.testclient import TestClient
from pymongo.errors import PyMongoError

import app5.main as service


def test_app5_health_calculation_and_history(monkeypatch) -> None:
    saved_records = []

    monkeypatch.setattr(service, "ping_db", lambda: None)

    def fake_save(record):
        saved_records.append({"id": "test-record-id", **record})
        return "test-record-id"

    monkeypatch.setattr(service, "save_calculation", fake_save)
    monkeypatch.setattr(service, "get_history", lambda limit=50: saved_records[-limit:])

    with TestClient(service.app) as client:
        health = client.get("/health")
        assert health.status_code == 200
        assert health.json() == {
            "service": "app5",
            "status": "healthy",
            "database": "connected",
        }

        invalid = client.post("/calculate", json={"a": "invalid", "b": 5})
        assert invalid.status_code == 422
        assert saved_records == []

        response = client.post("/calculate", json={"a": 10, "b": 5})
        assert response.status_code == 200
        body = response.json()
        assert body["service"] == "app5"
        assert body["id"] == "test-record-id"
        assert body["addition"] == 15
        assert body["subtraction"] == 5
        assert body["multiplication"] == 50

        history = client.get("/history?limit=10")
        assert history.status_code == 200
        history_body = history.json()
        assert history_body["service"] == "app5"
        assert history_body["count"] == 1
        assert history_body["history"][0]["id"] == "test-record-id"


def test_app5_health_returns_503_when_database_is_unavailable(monkeypatch) -> None:
    def unavailable():
        raise PyMongoError("private connection details")

    monkeypatch.setattr(service, "ping_db", unavailable)

    with TestClient(service.app) as client:
        response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database unavailable"
    assert "private connection details" not in response.text
