from fastapi import APIRouter
from app.schemas.task import TaskCreate
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/")
def create_task(task: TaskCreate):
    service = TaskService()
    return service.create_task(task)