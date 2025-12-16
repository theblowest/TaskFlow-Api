from datetime import datetime
from app.models.task import TaskPriority

def suggest_priority(due_date: datetime) -> TaskPriority:
    if not due_date:
        return TaskPriority.LOW
    
    delta = due_date.replace(tzinfo=None) - datetime.now().replace(tzinfo=None)

    if delta.days < 0:
        return TaskPriority.HIGH
        
    if delta.days <= 1:
        return TaskPriority.HIGH
        
    if delta.days <= 3:
        return TaskPriority.MEDIUM
        
    return TaskPriority.LOW