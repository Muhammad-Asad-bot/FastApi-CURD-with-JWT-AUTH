from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user, get_db_session
from app.crud.task import create_task, get_task, list_tasks, soft_delete_task, update_task
from app.crud.project import get_project
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services.background import due_soon_notification

router = APIRouter()


@router.post("/", response_model=TaskRead)
async def create_new_task(
    payload: TaskCreate,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    if payload.project_id:
        project = await get_project(db, project_id=payload.project_id, owner_id=current_user.id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    task = await create_task(db, owner_id=current_user.id, payload=payload)
    if task.due_date:
        background_tasks.add_task(due_soon_notification, task.title, task.due_date)
    return task


@router.get("/", response_model=list[TaskRead])
async def read_tasks(
    project_id: int | None = None,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    return await list_tasks(db, owner_id=current_user.id, project_id=project_id)


@router.put("/{task_id}", response_model=TaskRead)
async def update_existing_task(
    task_id: int,
    payload: TaskUpdate,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    task = await get_task(db, task_id=task_id, owner_id=current_user.id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    if payload.project_id:
        project = await get_project(db, project_id=payload.project_id, owner_id=current_user.id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    updated = await update_task(db, task, payload)
    return updated


@router.delete("/{task_id}", response_model=TaskRead)
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    task = await get_task(db, task_id=task_id, owner_id=current_user.id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return await soft_delete_task(db, task)


@router.post("/{task_id}/complete", response_model=TaskRead)
async def complete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    task = await get_task(db, task_id=task_id, owner_id=current_user.id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    task.status = "done"
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task
