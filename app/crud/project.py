from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


async def create_project(db: AsyncSession, owner_id: int, payload: ProjectCreate) -> Project:
    project = Project(name=payload.name, description=payload.description, owner_id=owner_id)
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return project


async def get_project(db: AsyncSession, project_id: int, owner_id: int) -> Project | None:
    result = await db.execute(
        select(Project).where(Project.id == project_id, Project.owner_id == owner_id, Project.is_deleted == False)
    )
    return result.scalars().first()


async def list_projects(db: AsyncSession, owner_id: int) -> list[Project]:
    result = await db.execute(select(Project).where(Project.owner_id == owner_id, Project.is_deleted == False))
    return result.scalars().all()


async def update_project(db: AsyncSession, project: Project, payload: ProjectUpdate) -> Project:
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(project, field, value)
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return project


async def soft_delete_project(db: AsyncSession, project: Project) -> Project:
    project.is_deleted = True
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return project
