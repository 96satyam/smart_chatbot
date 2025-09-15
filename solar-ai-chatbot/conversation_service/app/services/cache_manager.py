import redis
import hashlib
from typing import Optional

class CacheManager:
    """
    Manages the connection and operations for the Redis cache.
    This service is responsible for storing and retrieving cached responses
    to improve performance and reduce costs.
    """
    def __init__(self, host: str, port: int, db: int = 0):
        """
        Initializes the Redis connection.

        Args:
            host: The hostname of the Redis server.
            port: The port of the Redis server.
            db: The database number to use.
        """
        try:
            self.redis_client = redis.Redis(
                host=host, 
                port=port, 
                db=db, 
                decode_responses=True # Automatically decode responses to UTF-8
            )
            # Ping the server to ensure a connection is established.
            self.redis_client.ping()
            print("✅ Successfully connected to Redis.")
        except redis.exceptions.ConnectionError as e:
            print(f"❌ Could not connect to Redis: {e}")
            self.redis_client = None

    def _generate_cache_key(self, user_message: str) -> str:
        """
        Creates a consistent, unique key for a given user message.
        Using a hash ensures the key is a fixed length and safe for storage.
        """
        # Create a SHA-256 hash of the user's message
        return f"response:{hashlib.sha256(user_message.encode()).hexdigest()}"

    def get(self, user_message: str) -> Optional[str]:
        """
        Tries to retrieve a cached response for a given user message.

        Args:
            user_message: The user's input string.

        Returns:
            The cached response as a string, or None if it's not in the cache.
        """
        if not self.redis_client:
            return None
            
        cache_key = self._generate_cache_key(user_message)
        return self.redis_client.get(cache_key)

    def set(self, user_message: str, response: str, expiration_seconds: int = 3600):
        """
        Stores a response in the cache with a set expiration time.

        Args:
            user_message: The user's input string (used to generate the key).
            response: The AI-generated response to store.
            expiration_seconds: How long the entry should live in the cache (default is 1 hour).
        """
        if not self.redis_client:
            return
            
        cache_key = self._generate_cache_key(user_message)
        self.redis_client.setex(cache_key, expiration_seconds, response)

