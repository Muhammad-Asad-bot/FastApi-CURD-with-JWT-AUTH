from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user, get_db_session
from app.crud.project import create_project, get_project, list_projects, soft_delete_project, update_project
from app.schemas.project import ProjectCreate, ProjectRead, ProjectUpdate

router = APIRouter()


@router.post("/", response_model=ProjectRead)
async def create_new_project(
    payload: ProjectCreate,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    return await create_project(db, owner_id=current_user.id, payload=payload)


@router.get("/", response_model=list[ProjectRead])
async def read_projects(
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    return await list_projects(db, owner_id=current_user.id)


@router.put("/{project_id}", response_model=ProjectRead)
async def update_existing_project(
    project_id: int,
    payload: ProjectUpdate,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    project = await get_project(db, project_id=project_id, owner_id=current_user.id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return await update_project(db, project, payload)


@router.delete("/{project_id}", response_model=ProjectRead)
async def delete_project(
    project_id: int,
    db: AsyncSession = Depends(get_db_session),
    current_user=Depends(get_current_user),
):
    project = await get_project(db, project_id=project_id, owner_id=current_user.id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return await soft_delete_project(db, project)
