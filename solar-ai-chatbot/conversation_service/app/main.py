import sys
import os
from pathlib import Path

# --- Add the project root to the Python path ---
# This is the "campus map" that allows our service to find the 'shared' library.
# We go up two levels from this file's location (app/main.py -> conversation_service)
# This allows 'app' to be imported directly when 'conversation_service' is on the PYTHONPATH.
service_base_path = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(service_base_path))
# Additionally, add the project root to the Python path to find 'shared' library
project_root = service_base_path.parent
sys.path.insert(0, str(project_root))
# ---------------------------------------------

from fastapi import FastAPI
# Now using absolute imports, which is more robust
from .api.endpoints import health, chat, tasks 

app = FastAPI(
    title="Solar AI Chatbot - Conversation Service",
    description="Handles real-time user conversations, context management, and message processing.",
    version="0.3.0" # Bump version for new feature
)

# Connect the routers for each endpoint
app.include_router(health.router, tags=["Health"])
app.include_router(chat.router, prefix="/api", tags=["Chat"]) 
app.include_router(tasks.router, prefix="/api", tags=["Tasks"])

@app.get("/")
def read_root():
    return {"status": "Conversation Service is running"}
