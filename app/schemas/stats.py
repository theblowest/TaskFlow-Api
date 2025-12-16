from pydantic import BaseModel
from typing import List, Dict
from datetime import date

class DailyStats(BaseModel):
    date: date
    count: int

class StatsResponse(BaseModel):
    total_tasks: int
    completed_tasks: int 
    overdue_tasks: int
    productivity_heatmap: List[DailyStats]

    