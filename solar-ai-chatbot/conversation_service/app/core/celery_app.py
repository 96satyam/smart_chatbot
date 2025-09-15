import os
import sys
from pathlib import Path
from celery import Celery
from dotenv import load_dotenv

# Add the project root to the Python path
# This allows Celery to find 'conversation_service' as a top-level package.
project_root = Path(__file__).resolve().parent.parent.parent.parent # app/core/celery_app.py -> app -> conversation_service -> solar-ai-chatbot
sys.path.insert(0, str(project_root))

# Load environment variables from .env file
load_dotenv()

# Get the Redis URL from environment variables for the broker
# The broker is the "order board" where tasks are placed.
redis_url = f"redis://{os.getenv('REDIS_HOST', 'localhost')}:{os.getenv('REDIS_PORT', 6379)}/0"

# Create the Celery instance
# The first argument is the name of the current module.
# The 'broker' argument specifies the message broker to use (Redis in our case).
# The 'backend' is where task results are stored (we'll also use Redis for this).
celery_app = Celery(
    "conversation_service",
    broker=redis_url,
    backend=redis_url,
    include=["conversation_service.app.tasks"] # Explicitly tell Celery where to find our tasks
)

celery_app.conf.update(
    task_track_started=True,
)
