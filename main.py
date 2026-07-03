"""API FastAPI pour taskizer."""

from fastapi import FastAPI, HTTPException, Response

import store
from schemas import Task, TaskCreate

app = FastAPI(title="taskizer")


@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return store.list_tasks()


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    return store.add_task(payload.title)


@app.get("/tasks/{task_id}", response_model=Task)
def read_task(task_id: int):
    t = store.get_task(task_id)
    if t is None:
        raise HTTPException(status_code=404, detail="Tâche introuvable")
    return t


@app.post("/tasks/{task_id}/complete", response_model=Task)
def complete_task(task_id: int):
    t = store.complete_task(task_id)
    if t is None:
        raise HTTPException(status_code=404, detail="Tâche introuvable")
    return t


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    t = store.delete_task(task_id)
    if t is None:
        raise HTTPException(status_code=404, detail="Tâche introuvable")
    return Response(status_code=204)
