from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


async def create_task(db: AsyncSession, owner_id: int, payload: TaskCreate) -> Task:
    task = Task(
        title=payload.title,
        description=payload.description,
        status=payload.status,
        due_date=payload.due_date,
        priority=payload.priority,
        project_id=payload.project_id,
        owner_id=owner_id,
    )
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


async def get_task(db: AsyncSession, task_id: int, owner_id: int) -> Task | None:
    result = await db.execute(
        select(Task).where(Task.id == task_id, Task.owner_id == owner_id, Task.is_deleted == False)
    )
    return result.scalars().first()


async def list_tasks(db: AsyncSession, owner_id: int, project_id: int | None = None) -> list[Task]:
    query = select(Task).where(Task.owner_id == owner_id, Task.is_deleted == False)
    if project_id is not None:
        query = query.where(Task.project_id == project_id)
    result = await db.execute(query)
    return result.scalars().all()


async def update_task(db: AsyncSession, task: Task, payload: TaskUpdate) -> Task:
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(task, field, value)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


async def soft_delete_task(db: AsyncSession, task: Task) -> Task:
    task.is_deleted = True
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task
