from fastapi import FastAPI
from app.routers import auth, projects, tasks
from app.db.session import engine
from app.db.base import Base

app = FastAPI(title="CURD OPERATION WITH JWT TOKEN AUTHENTICATION")


@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
