# API

Base URL: http://127.0.0.1:8000

## Health

### GET /api/health
Returns server status.

Response 200:
{
  "status": "ok"
}

## Tasks

### GET /api/tasks
List tasks ordered by created_at descending.

Query params:
- done: optional boolean (true or false)

Response 200:
[
  {
    "id": 1,
    "title": "Buy milk",
    "description": "2L",
    "priority": "medium",
    "done": false,
    "created_at": "2026-03-20T10:15:00Z",
    "updated_at": "2026-03-20T10:15:00Z"
  }
]

### POST /api/tasks
Create new task.

Request body:
{
  "title": "Prepare demo",
  "description": "Record screencast",
  "priority": "high"
}

Response 201:
{
  "id": 2,
  "title": "Prepare demo",
  "description": "Record screencast",
  "priority": "high",
  "done": false,
  "created_at": "2026-03-20T10:20:00Z",
  "updated_at": "2026-03-20T10:20:00Z"
}

Validation:
- title: required, min 2 chars, max 120 chars
- description: optional, max 2000 chars
- priority: one of low, medium, high

### PATCH /api/tasks/{task_id}
Partial update of task fields.

Request body (any subset):
{
  "title": "Prepare final demo",
  "description": "Include chat history",
  "priority": "medium",
  "done": true
}

Response 200: updated task object
Response 404:
{
  "detail": "Task not found"
}

### DELETE /api/tasks/{task_id}
Delete task by id.

Response 204: empty body
Response 404:
{
  "detail": "Task not found"
}

### GET /api/tasks/summary
Get summary of tasks.

Response 200:
{
  "status_counts": {
    "done": 1,
    "not_done": 2
  },
  "priority_counts": {
    "low": 1,
    "medium": 1,
    "high": 1
  }
}
