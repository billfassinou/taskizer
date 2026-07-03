"""Store de tâches en mémoire.

Le compteur `_next_id` est monotone : il n'est jamais réutilisé, même après
une suppression, ce qui évite les collisions d'identifiants.
"""

tasks = []
_next_id = 1


def add_task(title):
    global _next_id
    t = {"id": _next_id, "title": title, "done": False}
    _next_id += 1
    tasks.append(t)
    return t


def list_tasks():
    return tasks


def get_task(task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None


def complete_task(task_id):
    t = get_task(task_id)
    if t is not None:
        t["done"] = True
    return t


def delete_task(task_id):
    t = get_task(task_id)
    if t is not None:
        tasks.remove(t)
    return t


def reset():
    """Vide le store et réinitialise le compteur (utile pour les tests)."""
    global _next_id
    tasks.clear()
    _next_id = 1
