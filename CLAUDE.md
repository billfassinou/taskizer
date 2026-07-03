# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Taskizer is a task manager in early development. Currently it is a single module, [app.py](app.py), holding an in-memory task store (`tasks` list) with three functions — `add_task`, `list_tasks`, `complete_task` — and a `__main__` demo block that seeds two tasks and prints them as a checklist. Tasks are dicts of `{id, title, done}`; `id` is assigned as `len(tasks)+1`.

## Commands

```bash
source .venv/bin/activate   # Python 3.9 virtualenv at .venv/
python app.py               # run the demo
pytest                      # run tests (none exist yet)
```

## Notes

- The `.venv/` includes FastAPI, uvicorn, httpx, and pytest, indicating the intended direction is a FastAPI web service with a pytest/httpx test suite — but none of that is wired up in the code yet.
- User-facing strings are in French (e.g. seeded task titles).


# taskizer
- Projet Python, mini-API de tâches.
- Lance les tests avec: python3 -m pytest -q
- Style: PEP 8, fonctions courtes, pas de dépendances inutiles.