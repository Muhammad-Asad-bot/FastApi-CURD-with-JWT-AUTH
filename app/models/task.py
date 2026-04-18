from datetime import datetime
from enum import Enum as PyEnum

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.db.base import Base


class TaskStatus(str, PyEnum):
    todo = "todo"
    in_progress = "in-progress"
    done = "done"


class TaskPriority(str, PyEnum):
    low = "low"
    medium = "medium"
    high = "high"


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, default="")
    status = Column(String, default=TaskStatus.todo.value)
    due_date = Column(DateTime, nullable=True)
    priority = Column(String, default=TaskPriority.medium.value)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=True)
    is_deleted = Column(Boolean, default=False, nullable=False)

    owner = relationship("User", back_populates="tasks")
    project = relationship("Project", back_populates="tasks")
