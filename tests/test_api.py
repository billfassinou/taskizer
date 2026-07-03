"""Tests de l'API taskizer."""

import pytest
from fastapi.testclient import TestClient

import store
from main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_store():
    store.reset()
    yield
    store.reset()


def test_create_task():
    r = client.post("/tasks", json={"title": "Apprendre Claude Code"})
    assert r.status_code == 201
    assert r.json() == {"id": 1, "title": "Apprendre Claude Code", "done": False}


def test_list_tasks():
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})
    r = client.get("/tasks")
    assert r.status_code == 200
    assert [t["title"] for t in r.json()] == ["A", "B"]


def test_read_task():
    created = client.post("/tasks", json={"title": "A"}).json()
    r = client.get(f"/tasks/{created['id']}")
    assert r.status_code == 200
    assert r.json() == created


def test_read_task_not_found():
    assert client.get("/tasks/999").status_code == 404


def test_complete_task():
    created = client.post("/tasks", json={"title": "A"}).json()
    r = client.post(f"/tasks/{created['id']}/complete")
    assert r.status_code == 200
    assert r.json()["done"] is True


def test_complete_task_not_found():
    assert client.post("/tasks/999/complete").status_code == 404


def test_delete_task():
    created = client.post("/tasks", json={"title": "A"}).json()
    assert client.delete(f"/tasks/{created['id']}").status_code == 204
    assert client.get(f"/tasks/{created['id']}").status_code == 404


def test_delete_task_not_found():
    assert client.delete("/tasks/999").status_code == 404


def test_id_not_reused_after_delete():
    first = client.post("/tasks", json={"title": "A"}).json()
    client.delete(f"/tasks/{first['id']}")
    second = client.post("/tasks", json={"title": "B"}).json()
    assert second["id"] != first["id"]
