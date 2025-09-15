# This module handles the low-level details of connecting to PostgreSQL.
# It uses SQLAlchemy for robust connection pooling and session management.

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
from dotenv import load_dotenv

# Load environment variables from a .env file in the service root
# Assumes the script is run from a service directory that has a .env file
load_dotenv()

# It's critical to get database credentials from environment variables
PG_USER = os.environ.get("PG_DB_USER", "solar_bot_user")
PG_PASSWORD = os.environ.get("PG_DB_PASSWORD")
PG_HOST = os.environ.get("PG_DB_HOST", "localhost")
PG_PORT = os.environ.get("PG_DB_PORT", "5432")
PG_DB_NAME = os.environ.get("PG_DB_NAME", "solar_chatbot")

if not PG_PASSWORD:
    raise ValueError("PG_DB_PASSWORD environment variable not set.")

DATABASE_URL = f"postgresql+psycopg2://{PG_USER}:{PG_PASSWORD}@{PG_HOST}:{PG_PORT}/{PG_DB_NAME}"

# The engine is the starting point for any SQLAlchemy application.
# It's a global object created just once for the entire application.
# pool_size and max_overflow control the connection pool.
engine = create_engine(
    DATABASE_URL,
    pool_size=10, # Number of connections to keep open in the pool
    max_overflow=20 # Number of connections to allow beyond pool_size
)

# A Sessionmaker is a factory for creating new Session objects.
# A Session is our "window" or "workspace" for all conversations with the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@contextmanager
def get_db_session() -> Session:
    """
    Provides a transactional scope around a series of database operations.
    This is a context manager that will automatically handle the lifecycle of a session.
    """
    session = SessionLocal()
    try:
        yield session
        session.commit() # Commit the transaction if everything was successful
    except Exception:
        session.rollback() # Roll back the transaction in case of an error
        raise
    finally:
        session.close() # Always close the session
