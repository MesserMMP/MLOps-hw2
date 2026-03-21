# MLOps HW2

FastAPI demo service for HW2: a small and visual task board (`Focus Board`) with:
- REST API (`/api/*`)
- Built-in web UI (`/`)
- Local SQLite storage (`tasks.db`)

This app is intentionally simple but real, so you can later add an LLM-powered feature via an agent.

## Quick start

1. Create/activate your virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run server:

```bash
uvicorn app.main:app --reload
```

4. Open:
- UI: `http://127.0.0.1:8000/`
- Swagger: `http://127.0.0.1:8000/docs`

## What is implemented

- `GET /api/health` - health check
- `GET /api/tasks?done=true|false` - list tasks (with optional status filter)
- `POST /api/tasks` - create task
- `PATCH /api/tasks/{task_id}` - update task fields
- `DELETE /api/tasks/{task_id}` - delete task
- `GET /api/tasks/summary` - get summary of tasks

## Project structure

```text
app/
	main.py          # FastAPI app and routes
	database.py      # SQLAlchemy engine/session/base
	models.py        # DB model
	schemas.py       # Pydantic schemas
	crud.py          # CRUD helpers
static/
	style.css        # UI styles
	app.js           # Frontend logic
templates/
	index.html       # Main page
requirements.txt
README.md
AGENTS.md
API.md
CHANGELOG.md
FEATURE_PLAN_HW2.md
tests/
	test_api.py
pyproject.toml
```

## Quality checks

Install dependencies first, then run:

python -m ruff check .
python -m pytest

## HW2 evidence files

- AGENTS.md
- API.md
- CHANGELOG.md
- FEATURE_PLAN_HW2.md
- HW2_FULL_SCORE_CHECKLIST.md
