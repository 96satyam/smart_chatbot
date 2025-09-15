from pydantic import BaseModel, UUID4
from datetime import datetime

# Pydantic models define the structure of our API data.
# They provide automatic validation and documentation.

# Base model with common attributes
class MessageBase(BaseModel):
    content: str
    sender_type: str  # 'user' or 'bot'

# Model for creating a new message (input to the API)
class MessageCreate(MessageBase):
    pass

# Model for representing a message in the database (output from the API)
class Message(MessageBase):
    message_id: UUID4
    conversation_id: UUID4
    timestamp: datetime

    class Config:
        # This allows the model to be created from ORM objects (like SQLAlchemy models)
        from_attributes = True