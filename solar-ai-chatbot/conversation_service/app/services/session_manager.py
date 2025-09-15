import redis
import json
from typing import List, Dict, Any
from conversation_service.app.core.config import settings

# A simple in-memory cache for demonstration if Redis is not available.
# In a real production environment, Redis would be required.
_memory_cache = {}

class SessionManager:
    """
    Manages the short-term conversational memory (session) for each user.
    Uses Redis to store and retrieve the recent history of a conversation.
    """
    def __init__(self, host: str = settings.REDIS_HOST, port: int = settings.REDIS_PORT):
        try:
            # Connect to the Redis instance. decode_responses=True is important.
            self.redis_client = redis.Redis(host=host, port=port, decode_responses=True)
            self.redis_client.ping()
            print("✅ Successfully connected to Redis for session management.")
        except redis.exceptions.ConnectionError as e:
            print(f"⚠️ Redis connection failed for session management: {e}. Falling back to in-memory cache.")
            self.redis_client = None

    def _get_session_key(self, user_id: str) -> str:
        """Generates a consistent Redis key for a user's session."""
        return f"session:{user_id}"

    def get_conversation_history(self, user_id: str, limit: int = 10) -> List[Dict[str, str]]:
        """
        Retrieves the recent conversation history for a user.
        Returns a list of message dictionaries.
        """
        key = self._get_session_key(user_id)
        
        if self.redis_client:
            # LTRIM keeps the list to a fixed size, acting as a sliding window.
            self.redis_client.ltrim(key, -limit, -1)
            history_json = self.redis_client.lrange(key, 0, -1)
            return [json.loads(item) for item in history_json]
        else: # Fallback to in-memory cache
            return _memory_cache.get(key, [])

    def update_conversation_history(self, user_id: str, user_message: str, bot_response: str, max_length: int = 10, ttl: int = 3600):
        """
        Adds the latest user message and bot response to the history.
        Maintains a fixed-length conversation window.
        """
        key = self._get_session_key(user_id)
        
        # Structure the new messages
        new_entries = [
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": bot_response}
        ]
        
        if self.redis_client:
            # Push the new entries to the right of the list
            for entry in new_entries:
                self.redis_client.rpush(key, json.dumps(entry))
            
            # Trim the list to keep only the last `max_length` messages
            self.redis_client.ltrim(key, -max_length, -1)
            
            # Set or refresh the expiration time for the session
            self.redis_client.expire(key, ttl)
        else: # Fallback to in-memory cache
            if key not in _memory_cache:
                _memory_cache[key] = []
            _memory_cache[key].extend(new_entries)
            _memory_cache[key] = _memory_cache[key][-max_length:]
