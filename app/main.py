from pathlib import Path
from typing import Annotated, Generator

from fastapi import Depends, FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from typing import Any
from sqlalchemy import select

from app import crud, models, schemas
from app.database import SessionLocal, init_db

init_db()

app = FastAPI(
    title="Focus Board API",
    description="Simple task board API for MLOps HW2.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DbDep = Annotated[Session, Depends(get_db)]


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/tasks", response_model=list[schemas.TaskRead])
def get_tasks(
    db: DbDep,
    done: bool | None = Query(default=None, description="Filter by completion status"),
):
    return crud.list_tasks(db, done=done)


@app.post("/api/tasks", response_model=schemas.TaskRead, status_code=201)
def create_task(payload: schemas.TaskCreate, db: DbDep):
    return crud.create_task(db, payload)


@app.patch("/api/tasks/{task_id}", response_model=schemas.TaskRead)
def patch_task(task_id: int, payload: schemas.TaskUpdate, db: DbDep):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return crud.update_task(db, task, payload)


@app.get("/api/tasks/summary", response_model=schemas.TaskSummary)
def get_tasks_summary_endpoint(db: DbDep):
    return crud.get_tasks_summary(db)

@app.delete("/api/tasks/{task_id}", status_code=204)
def remove_task(task_id: int, db: DbDep):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    crud.delete_task(db, task)
    return None
