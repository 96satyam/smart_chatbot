from fastapi import APIRouter

# An API router allows us to group related endpoints.
# This keeps our main.py file clean.
router = APIRouter()

@router.get("/ping", summary="Check if the service is alive")
def ping():
    """
    A simple endpoint that can be used for health checks.
    Returns a 200 OK response with a "pong" message.
    """
    return {"ping": "pong!"}