from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthcheck() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_task() -> None:
    payload = {
        "title": "Test from pytest",
        "description": "Created in automated test",
        "priority": "medium",
    }

    created = client.post("/api/tasks", json=payload)
    assert created.status_code == 201
    data = created.json()
    task_id = data["id"]

    listed = client.get("/api/tasks")
    assert listed.status_code == 200
    assert any(task["id"] == task_id for task in listed.json())

    removed = client.delete(f"/api/tasks/{task_id}")
    assert removed.status_code == 204
