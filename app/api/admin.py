from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.task import Task
from app.models.user import User
from app.schemas.task import TaskResponse
from app.api.deps import get_current_admin

router = APIRouter()

@router.get("/tasks", response_model=List[TaskResponse])
async def read_all_users_tasks(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_admin: User = Depends(get_current_admin) 
):
    query = select(Task).offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()