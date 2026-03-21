import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, engine, SessionLocal

@pytest.fixture(autouse=True)
def reset_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield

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


def test_get_tasks_summary_empty_db() -> None:
    response = client.get("/api/tasks/summary")
    assert response.status_code == 200
    assert response.json() == {
        "status_counts": {"done": 0, "not_done": 0},
        "priority_counts": {"low": 0, "medium": 0, "high": 0}
    }


def test_get_tasks_summary_non_empty_db() -> None:
    payload = {
        "title": "Test from pytest",
        "description": "Created in automated test",
        "priority": "medium",
    }

    created = client.post("/api/tasks", json=payload)
    assert created.status_code == 201

    response = client.get("/api/tasks/summary")
    assert response.status_code == 200
    assert response.json() == {
        "status_counts": {"done": 0, "not_done": 1},
        "priority_counts": {"low": 0, "medium": 1, "high": 0}
    }
