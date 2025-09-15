from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv
import os

# Using Pydantic's BaseSettings allows us to manage environment variables
# with type validation and a centralized structure.

# Load environment variables from .env file
load_dotenv(dotenv_path="/mnt/c/Users/Hp/chatbot/solar-ai-chatbot/conversation_service/.env")

class Settings(BaseSettings):
    # It's good practice to define all expected environment variables here.
    OPENAI_API_KEY: str

    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379

    PINECONE_API_KEY: str
    NEO4J_URI: str
    NEO4J_USER: str
    NEO4J_PASSWORD: str
    NEO4J_DATABASE: str
    AURA_INSTANCEID: str
    AURA_INSTANCENAME: str
    PG_DB_PASSWORD: str

model_config = SettingsConfigDict(extra="ignore")

# Create a single, importable instance of the settings
settings = Settings()
