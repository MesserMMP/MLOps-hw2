from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

Priority = Literal["low", "medium", "high"]


class TaskBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=120)
    description: str = Field(default="", max_length=2000)
    priority: Priority = "medium"


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    priority: Priority | None = None
    done: bool | None = None


from typing import Dict

class TaskSummary(BaseModel):
    status_counts: dict[str, int]
    priority_counts: dict[str, int]

class TaskRead(TaskBase):
    id: int
    done: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
