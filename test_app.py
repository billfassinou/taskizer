import pytest

import store


@pytest.fixture(autouse=True)
def clear_tasks():
    """Réinitialise le store en mémoire avant chaque test."""
    store.reset()
    yield
    store.reset()


def test_add_task_returns_task():
    t = store.add_task("Écrire des tests")
    assert t == {"id": 1, "title": "Écrire des tests", "done": False}


def test_add_task_increments_id():
    first = store.add_task("Tâche 1")
    second = store.add_task("Tâche 2")
    assert first["id"] == 1
    assert second["id"] == 2


def test_add_task_appends_to_store():
    store.add_task("Tâche")
    assert len(store.tasks) == 1


def test_list_tasks_empty():
    assert store.list_tasks() == []


def test_list_tasks_returns_added_tasks():
    store.add_task("A")
    store.add_task("B")
    titles = [t["title"] for t in store.list_tasks()]
    assert titles == ["A", "B"]


def test_complete_task_marks_done():
    t = store.add_task("À terminer")
    result = store.complete_task(t["id"])
    assert result["done"] is True
    assert store.tasks[0]["done"] is True


def test_complete_task_returns_the_task():
    t = store.add_task("À terminer")
    assert store.complete_task(t["id"]) is t


def test_complete_task_unknown_id_returns_none():
    store.add_task("Existe")
    assert store.complete_task(999) is None


def test_get_task_unknown_id_returns_none():
    assert store.get_task(999) is None


def test_delete_task_removes_it():
    t = store.add_task("À supprimer")
    assert store.delete_task(t["id"]) is t
    assert store.list_tasks() == []


def test_delete_task_unknown_id_returns_none():
    assert store.delete_task(999) is None


def test_id_not_reused_after_delete():
    first = store.add_task("A")
    store.delete_task(first["id"])
    second = store.add_task("B")
    assert second["id"] == 2
