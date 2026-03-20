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


def delete_task(db: Session, task: models.Task) -> None:
    db.delete(task)
    db.commit()
