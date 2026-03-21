from collections import Counter
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas


def create_task(db: Session, payload: schemas.TaskCreate) -> models.Task:
    task = models.Task(**payload.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int) -> models.Task | None:
    stmt = select(models.Task).where(models.Task.id == task_id)
    return db.scalar(stmt)


def list_tasks(db: Session, done: bool | None = None) -> list[models.Task]:
    stmt = select(models.Task).order_by(models.Task.created_at.desc())
    if done is not None:
        stmt = stmt.where(models.Task.done == done)
    return list(db.scalars(stmt).all())


def update_task(db: Session, task: models.Task, payload: schemas.TaskUpdate) -> models.Task:
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks_summary(db: Session) -> dict[str, Any]:
    tasks = list_tasks(db)
    status_counts = Counter(task.done for task in tasks)
    priority_counts = Counter(task.priority for task in tasks)
    # Ensure all priority keys are present
    all_priorities = ["low", "medium", "high"]
    priority_counts_dict = {p: priority_counts.get(p, 0) for p in all_priorities}
    return {
        "status_counts": {"done": status_counts[True], "not_done": status_counts[False]},
        "priority_counts": priority_counts_dict
    }

def delete_task(db: Session, task: models.Task) -> None:
    db.delete(task)
    db.commit()
