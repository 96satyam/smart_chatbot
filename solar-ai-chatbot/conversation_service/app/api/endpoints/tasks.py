# This file creates the "Order Pickup Counter" for our asynchronous system.
from fastapi import APIRouter
from pydantic import BaseModel
from conversation_service.app.core.celery_app import celery_app
from celery.result import AsyncResult
from typing import Any, Optional

router = APIRouter()

class TaskStatusResponse(BaseModel):
    task_id: str
    status: str
    result: Optional[Any] = None # The result can be of any type, or None if not ready

@router.get(
    "/tasks/{task_id}",
    response_model=TaskStatusResponse,
    summary="Check the status and result of a background task"
)
def get_task_status(task_id: str):
    """
    Retrieves the status and result of a Celery task.
    
    - **task_id**: The ID of the task returned by the /api/chat endpoint.
    """
    # Use the task_id to get the task result object from Celery's backend (Redis)
    task_result: AsyncResult = celery_app.AsyncResult(task_id)
    
    result = None
    if task_result.successful():
        # If the task completed successfully, get its return value.
        result = task_result.get()
    elif task_result.failed():
        # If the task failed, you might want to log the error.
        # For the user, we can just report the failure status.
        result = str(task_result.info) # Get the exception info
        
    return {
        "task_id": task_id,
        "status": task_result.state, # PENDING, STARTED, SUCCESS, FAILURE, etc.
        "result": result
    }
