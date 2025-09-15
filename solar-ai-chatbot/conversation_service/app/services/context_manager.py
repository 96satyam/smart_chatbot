from typing import Dict, Any, List
from .session_manager import SessionManager

class ContextManager:
    """
    Aggregates all necessary context for generating a rich prompt.
    This is now upgraded to use the SessionManager for real conversation history.
    """
    def __init__(self, session_manager: SessionManager):
        # We now require a session manager to be injected.
        self.session_manager = session_manager

    def aggregate_context(self, user_id: str) -> Dict[str, Any]:
        """
        Gathers context from various sources. For now, it focuses on conversation history.
        In the future, this will also fetch user profile data from PostgreSQL.
        """
        print(f"Aggregating context for user_id: {user_id}...")
        
        # Fetch real conversation history from the session manager.
        conversation_history = self.session_manager.get_conversation_history(user_id)
        
        # Placeholder for future user profile data from PostgreSQL
        user_profile = {
            "user_id": user_id,
            "expertise_level": 5, # Will be fetched from DB
            "preferred_style": "technical" # Will be fetched from DB
        }
        
        aggregated = {
            "user_profile": user_profile,
            "conversation_history": conversation_history,
             "retrieved_knowledge": [
                # Relevant knowledge chunks from Pinecone would go here in a future step
            ]
        }
        print(f"Aggregated context: {aggregated}")
        return aggregated

