from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from datetime import datetime, timedelta

from app.db.session import get_db
from app.models.task import Task, TaskStatus
from app.models.user import User
from app.api.deps import get_current_user
from app.schemas.stats import StatsResponse

router = APIRouter()

@router.get("/", response_model=StatsResponse)
async def get_user_stats(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
   
    total_query = select(func.count(Task.id)).where(Task.user_id == current_user.id)
    total_result = await db.execute(total_query)
    total_tasks = total_result.scalar() or 0

    completed_query = select(func.count(Task.id)).where(
        and_(Task.user_id == current_user.id, Task.status == TaskStatus.DONE)
    )
    completed_result = await db.execute(completed_query)
    completed_tasks = completed_result.scalar() or 0


    overdue_query = select(func.count(Task.id)).where(
        and_(
            Task.user_id == current_user.id,
            Task.status != TaskStatus.DONE,
            Task.due_date < datetime.now()
        )
    )
    overdue_result = await db.execute(overdue_query)
    overdue_tasks = overdue_result.scalar() or 0


    seven_days_ago = datetime.now() - timedelta(days=7)
    
    heatmap_query = (
        select(
            func.date(Task.created_at).label("date"), 
            func.count(Task.id).label("count")    
        )
        .where(
            and_(
                Task.user_id == current_user.id,
                Task.status == TaskStatus.DONE,     
                Task.created_at >= seven_days_ago    
            )
        )
        .group_by(func.date(Task.created_at))         
    )
    
    heatmap_result = await db.execute(heatmap_query)
    heatmap_data = heatmap_result.all() 

    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "overdue_tasks": overdue_tasks,
        "productivity_heatmap": [
            {"date": row.date, "count": row.count} for row in heatmap_data
        ]
    }