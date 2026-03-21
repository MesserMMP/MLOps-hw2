# Feature Plan for HW2

## Feature name
Task timeline and summary endpoint

## Goal
Add a small but visible feature to the existing task service that can be implemented via an agent connected to local LLM.

## Scope
- Add endpoint GET /api/tasks/summary
- Return counts by status and priority
- Show summary block on UI
- Keep existing CRUD behavior unchanged

## Plan and Act steps
1. Analyze existing API and DB model.
2. Design response schema for summary endpoint.
3. Implement backend aggregation logic.
4. Add frontend rendering for summary cards.
5. Add/adjust tests for summary endpoint and core flows.
6. Run lint and test commands.
7. Update docs and changelog.

## Validation commands
- python -m ruff check .
- python -m pytest

## Expected result
- Summary endpoint returns correct totals.
- UI displays summary values.
- Lint and tests pass.
- API.md and CHANGELOG.md include feature updates.

## Status
- [x] Analyze existing API and DB model.
- [x] Design response schema for summary endpoint.
- [x] Implement backend aggregation logic.
- [x] Add frontend rendering for summary cards.
- [x] Add/adjust tests for summary endpoint and core flows.
- [x] Run lint and test commands.
- [x] Update docs and changelog.
