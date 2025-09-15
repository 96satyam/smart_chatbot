# This endpoint is now much lighter. It only creates a background task.
from fastapi import APIRouter
from pydantic import BaseModel
from ...tasks import generate_ai_response_task

router = APIRouter()

class ChatRequest(BaseModel):
    user_id: str
    user_message: str

class ChatResponse(BaseModel):
    task_id: str
    status: str
    message: str

@router.post(
    "/chat",
    response_model=ChatResponse,
    summary="Submit a user message for asynchronous processing"
)
def process_chat_async(request: ChatRequest):
    """
    This endpoint is now asynchronous.
    It receives a user message, creates a background task for the AI to process it,
    and immediately returns a task ID to the client.
    """
    print(f"Received request for user: {request.user_id}. Queueing task...")
    
    # Instead of running the logic, we call `.delay()` on our task.
    # This sends the task to the Celery queue (our Redis "order board").
    task = generate_ai_response_task.delay(
        user_id=request.user_id,
        user_message=request.user_message
    )
    
    print(f"Task queued with ID: {task.id}")
    
    # Immediately return a response to the user.
    return {
        "task_id": task.id,
        "status": "processing",
        "message": "Your request is being processed. You can check the status later using the task ID."
    }
