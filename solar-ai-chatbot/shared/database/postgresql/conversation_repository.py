# This is our first concrete implementation of the BaseRepository.
# It's a specialized "librarian" that knows how to handle conversations and messages.

from typing import List, Dict, Any
from uuid import UUID
from .models import Conversation, Message, User
from .base_repository import BaseRepository
from sqlalchemy.orm import Session

class ConversationRepository(BaseRepository[Conversation]):
    def __init__(self, session: Session):
        # We initialize with the Conversation model
        super().__init__(session, Conversation)

    def create_conversation_with_messages(
        self, user_id: UUID, conversation_history: List[Dict[str, Any]], summary: str = None
    ) -> Conversation:
        """
        Creates a new conversation and all its associated messages in a single transaction.
        """
        # First, ensure the user exists. In a real app, you might fetch or create.
        # For our sample data, we assume the user exists.
        user = self.session.query(User).filter(User.user_id == user_id).first()
        if not user:
            # This would be an important error to handle in a real system.
            # For now, we'll raise an error if the user isn't from our seed data.
            raise ValueError(f"User with ID {user_id} not found.")

        # Create the parent Conversation record
        new_conversation = Conversation(
            user_id=user.user_id,
            conversation_summary=summary
        )
        self.session.add(new_conversation)
        
        # This is important: flush the session to assign a conversation_id to new_conversation
        self.session.flush()

        # Create each Message record, linking it to the new conversation
        for msg in conversation_history:
            new_message = Message(
                conversation_id=new_conversation.conversation_id,
                sender_type=msg.get("role"),
                content=msg.get("content")
            )
            self.session.add(new_message)
            
        return new_conversation
