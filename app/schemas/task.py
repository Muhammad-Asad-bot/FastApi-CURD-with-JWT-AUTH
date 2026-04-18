from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = ""
    status: Optional[str] = "todo"
    due_date: Optional[datetime] = None
    priority: Optional[str] = "medium"
    project_id: Optional[int] = None


class TaskCreate(TaskBase):
    title: str


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    due_date: Optional[datetime] = None
    priority: Optional[str] = None
    project_id: Optional[int] = None


class TaskRead(TaskBase):
    id: int
    owner_id: int
    is_deleted: bool

    model_config = {
        "from_attributes": True
    }
