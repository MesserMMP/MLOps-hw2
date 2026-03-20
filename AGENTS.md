# AGENTS

## Goal
Use local OpenAI-compatible LLM endpoint to implement features in Plan and Act mode for this project.

## Project context
- Stack: FastAPI + SQLAlchemy + Jinja2 + vanilla JS.
- Main app: app/main.py
- API routes are under /api/*
- UI page is served at /

## Mandatory workflow
1. Write and save feature plan in a dedicated markdown file before coding.
2. Implement changes in small steps.
3. Run linters and tests after implementation.
4. Update docs: README.md, API.md, CHANGELOG.md.
5. Summarize what changed and what was validated.

## Coding rules
- Python version target: 3.12.
- Keep changes minimal and readable.
- Do not break existing API behavior unless explicitly requested.
- If changing API contract, update API.md in the same task.
- Add or update tests for every new endpoint or behavior change.

## Commands agent should use
- Install: pip install -r requirements.txt
- Run server: python -m uvicorn app.main:app --reload
- Lint: python -m ruff check .
- Format imports/style fix if needed: python -m ruff check . --fix
- Tests: python -m pytest

## Definition of done
- Feature works manually through UI or Swagger.
- Linter passes.
- Tests pass.
- Plan file, API.md, CHANGELOG.md are updated.
