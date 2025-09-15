from typing import Dict, Any, List
from .session_manager import SessionManager
from .emotion_analyzer import EmotionAnalyzer

class ContextManager:
    """
    Aggregates all necessary context for generating a rich prompt.
    This is now upgraded to use the SessionManager for history and the
    EmotionAnalyzer for real-time emotional context.
    """
    def __init__(self, session_manager: SessionManager, emotion_analyzer: EmotionAnalyzer):
        """
        Requires both a SessionManager and an EmotionAnalyzer to be injected.
        """
        self.session_manager = session_manager
        self.emotion_analyzer = emotion_analyzer

    def aggregate_context(self, user_id: str, user_message: str) -> Dict[str, Any]:
        """
        Gathers context from various sources, now including the user's current emotion.
        """
        print(f"Aggregating context for user_id: {user_id}...")
        
        # 1. Fetch real conversation history from the session manager.
        conversation_history = self.session_manager.get_conversation_history(user_id)
        
        # 2. Analyze the emotion of the CURRENT user message.
        current_emotion = self.emotion_analyzer.analyze_emotion(user_message)

        # 3. Placeholder for future user profile data from PostgreSQL
        user_profile = {
            "user_id": user_id,
            "expertise_level": 5, # Will be fetched from DB
            "preferred_style": "technical" # Will be fetched from DB
        }
        
        aggregated = {
            "user_profile": user_profile,
            "conversation_history": conversation_history,
            "current_emotion": current_emotion, # Add the detected emotion to the context
            "retrieved_knowledge": [
                # Relevant knowledge chunks from Pinecone would go here in a future step
            ]
        }
        print(f"Aggregated context: {aggregated}")
        return aggregated

