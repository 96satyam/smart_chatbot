# This file defines the abstract base class for all our repositories.
# It provides a consistent interface for common database operations (CRUD).
from typing import TypeVar, Generic, Type, Any
from sqlalchemy.orm import Session

# Create a generic type variable for our SQLAlchemy models
ModelType = TypeVar("ModelType")

class BaseRepository(Generic[ModelType]):
    """
    A generic base class for data repositories.
    Provides basic CRUD (Create, Read, Update, Delete) operations.
    """
    def __init__(self, session: Session, model: Type[ModelType]):
        """
        Initializes the repository with a database session and a model.
        
        :param session: The SQLAlchemy session to use for database operations.
        :param model: The SQLAlchemy model class this repository will manage.
        """
        self.session = session
        self.model = model

    def get(self, id: Any) -> ModelType | None:
        """
        Retrieves a single record by its primary key.
        """
        return self.session.query(self.model).get(id)

    def create(self, **kwargs: Any) -> ModelType:
        """
        Creates a new record in the database.
        """
        instance = self.model(**kwargs)
        self.session.add(instance)
        # Note: The actual commit is handled by the get_db_session context manager
        return instance

    def get_all(self, skip: int = 0, limit: int = 100):
        """
        Retrieves a list of records with pagination.
        """
        return self.session.query(self.model).offset(skip).limit(limit).all()
