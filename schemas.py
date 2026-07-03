"""Schémas Pydantic pour l'API des tâches."""

from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str


class Task(BaseModel):
    id: int
    title: str
    done: bool
