# This file will contain all our background tasks that Celery will execute.
from .core.celery_app import celery_app
from .services.response_generator import ResponseGenerator
from .services.llm_client import LLMClient
from .services.prompt_manager import PromptManager
from .services.context_manager import ContextManager
from .services.safety_manager import SafetyManager
from .services.cache_manager import CacheManager
from .services.session_manager import SessionManager
from .services.emotion_analyzer import EmotionAnalyzer # Import EmotionAnalyzer
from .core.config import settings

# In a real, larger application, you would manage these dependencies
# more robustly, perhaps with a singleton pattern or a service container.
# For now, we instantiate them within the task.

@celery_app.task(name="generate_ai_response")
def generate_ai_response_task(user_id: str, user_message: str):
    """
    This is the main background task that performs the heavy AI processing.
    It will be executed by a Celery worker, not the main API server.
    """
    print(f"Celery worker received task for user: {user_id}")
    
    # Manually instantiate all the services needed for the response generation.
    # Note: This is where connection pooling for databases would be critical.
    # Each task run would get a connection from the pool.
    cache_manager = CacheManager(host=settings.REDIS_HOST, port=settings.REDIS_PORT)
    session_manager = SessionManager(host=settings.REDIS_HOST, port=settings.REDIS_PORT)
    emotion_analyzer = EmotionAnalyzer() # Instantiate EmotionAnalyzer
    context_manager = ContextManager(session_manager=session_manager, emotion_analyzer=emotion_analyzer) # Pass emotion_analyzer
    safety_manager = SafetyManager()
    llm_client = LLMClient()
    prompt_manager = PromptManager()
    
    response_generator = ResponseGenerator(
        llm_client=llm_client,
        prompt_manager=prompt_manager,
        context_manager=context_manager,
        safety_manager=safety_manager,
        cache_manager=cache_manager,
        session_manager=session_manager
    )
    
    # Execute the synchronous response generation logic within the background task
    final_response = response_generator.generate_response(
        user_id=user_id,
        user_message=user_message
    )
    
    print(f"Task for user {user_id} completed. Response: {final_response[:50]}...")
    return final_response
