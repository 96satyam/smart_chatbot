# Solar AI Chatbot

## Overview

The Solar AI Chatbot is an advanced, asynchronous conversational AI platform designed to provide comprehensive assistance and information related to solar technology. It acts as a digital mentor, leveraging various AI agents, a robust knowledge base, and sophisticated conversational memory to deliver accurate, context-aware, and personalized responses to users.

## Architecture

The project follows a microservices architecture, with a clear separation of concerns across different components and services.

### 1. Conversation Service (`conversation_service/`)

This is the core service handling user interactions, now enhanced with emotion-aware processing.

*   **FastAPI Application (`app/main.py`):**
    *   Exposes RESTful API endpoints for real-time chat and asynchronous task status retrieval.
    *   Utilizes FastAPI for high-performance API development.
    *   Integrates with Celery for offloading heavy AI processing, ensuring a responsive user experience.
    *   Includes a `/ping` endpoint for health checks.

*   **Celery Background Tasks (`app/tasks.py`, `app/core/celery_app.py`):**
    *   Manages asynchronous execution of AI-intensive operations, such as `generate_ai_response_task`.
    *   Uses Redis as both a message broker and a backend for storing task results, ensuring responsiveness of the main API.
    *   Tasks now orchestrate emotion analysis, context aggregation, and response generation.

*   **Core Services (`app/services/`):**
    *   **`CacheManager`:** Implements caching mechanisms using Redis to store and retrieve AI-generated responses, reducing latency and computational costs.
    *   **`ContextManager`:** Aggregates diverse contextual information, including user profiles, real-time conversation history, and **real-time emotional state** (derived from `EmotionAnalyzer`), to enrich prompt generation.
    *   **`EmotionAnalyzer`:** Utilizes a pre-trained Hugging Face `distilroberta-base` model to detect the emotional tone of user messages, enabling the AI to respond with greater empathy and contextual awareness.
    *   **`LLMClient`:** Encapsulates all interactions with the OpenAI API, handling prompt submission and response retrieval, including conversation history.
    *   **`PromptManager`:** Dynamically constructs and manages system prompts, combining a base persona with contextual data, including detected emotions, to guide the AI's behavior and response style.
    *   **`SafetyManager`:** Ensures content safety by validating both user input and AI output against a custom blocklist and a profanity-check library.
    *   **`SessionManager`:** Manages short-term conversational memory, storing and retrieving recent message exchanges for each user session in Redis, now using `update_conversation_history` for robust history management.

### 2. Data Management

The project utilizes a multi-modal database approach to handle different types of data efficiently.

*   **PostgreSQL (`shared/database/postgresql/`):**
    *   **Relational Data:** Stores structured data such as user accounts, conversation metadata, and individual messages.
    *   **SQLAlchemy ORM:** Provides an object-relational mapping layer for Python applications to interact with PostgreSQL.
    *   **`BaseRepository`:** A generic base class offering standard CRUD (Create, Read, Update, Delete) operations for database models.
    *   **`ConversationRepository`:** A specialized repository extending `BaseRepository` to manage conversations and their associated messages.
    *   **Migrations (`migrations/`):** SQL scripts (`001_initial_schema.sql`, `002_add_user_profiles.sql`, `003_add_conversations.sql`, `003_alter_user_password_constraint.sql`, `004_add_agents.sql`, `004_add_conversation_summary.sql`, `005_add_knowledge_base.sql`, `005_add_performance_indexes.sql`) define the database schema, including tables for users, conversations, messages, agents, and knowledge articles. They also establish critical row-level security policies and performance indexes.

*   **Neo4j (`shared/database/neo4j/`):**
    *   **Knowledge Graph:** Used for building and querying a knowledge graph that represents relationships between AI agents and various solar-related topics.
    *   **`KnowledgeGraphBuilder`:** Connects to Neo4j and populates the graph from processed documentation chunks.

*   **Pinecone (`shared/database/vectordb/pinecone_client.py`):**
    *   **Vector Database:** Stores high-dimensional vector embeddings of knowledge articles, enabling efficient semantic search and retrieval.
    *   **`pineconesetup.py`:** Script for initializing and managing the Pinecone index.

### 3. Data Processing & Validation (`shared/utils/`)

These utilities are crucial for preparing and maintaining the quality of the data used by the AI.

*   **`data_processing/`:**
    *   **`document_chunker.py`:** Splits raw documentation content (e.g., Markdown files) into smaller, semantically coherent chunks, attaching rich metadata for better retrieval.
    *   **`embedding_generator.py`:** Generates vector embeddings for these text chunks using OpenAI's embedding models and uploads them to Pinecone for vector search.
    *   **`graph_builder.py`:** Populates the Neo4j knowledge graph with relationships extracted from the processed data.
    *   **`sample_data_loader.py`:** Script for loading initial sample user and conversation data into the PostgreSQL database for development and testing.

*   **`validation/`:**
    *   **`data_validator.py`:** Contains functions to perform structural and semantic quality checks on the chunked documentation and generated embeddings, ensuring data integrity and relevance.

### 4. Configuration & Environment

*   **Environment Variables (`.env.example`, `conversation_service/.env`):**
    *   Manages sensitive configurations such as API keys (OpenAI, Pinecone), database credentials (PostgreSQL, Neo4j), and Redis connection settings.
    *   `pydantic-settings` is used for robust environment variable management with type validation.

## Getting Started

### Prerequisites

*   Python 3.9+
*   Docker (for local development with `docker-compose`)
*   PostgreSQL database instance
*   Redis instance
*   Neo4j AuraDB instance (or local Neo4j)
*   Pinecone account and API key
*   OpenAI API key

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-repo/solar-ai-chatbot.git
    cd solar-ai-chatbot
    ```

2.  **Set up environment variables:**
    Create a `.env` file in the root directory and in `conversation_service/` based on `.env.example`.
    ```ini
    # .env (root)
    OPENAI_API_KEY="your_openai_api_key"
    PINECONE_API_KEY="your_pinecone_api_key"
    NEO4J_URI="your_neo4j_uri"
    NEO4J_USER="neo4j"
    NEO4J_PASSWORD="your_neo4j_password"
    NEO4J_DATABASE="neo4j" # Or your specific database name
    PG_DB_USER="solar_bot_user"
    PG_DB_PASSWORD="your_pg_password"
    PG_DB_HOST="localhost"
    PG_DB_PORT="5432"
    PG_DB_NAME="solar_chatbot"
    REDIS_HOST="localhost"
    REDIS_PORT="6379"

    # conversation_service/.env (inside conversation_service folder)
    OPENAI_API_KEY="your_openai_api_key"
    REDIS_HOST="localhost"
    REDIS_PORT="6379"
    PINECONE_API_KEY="your_pinecone_api_key"
    NEO4J_URI="your_neo4j_uri"
    NEO4J_USER="neo4j"
    NEO4J_PASSWORD="your_neo4j_password"
    NEO4J_DATABASE="neo4j"
    PG_DB_PASSWORD="your_pg_password"
    ```

3.  **Install Python dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run Database Migrations and Seed Data:**
    ```bash
    python solar-ai-chatbot/data/run_full_migration.py
    ```
    This script will:
    *   Apply all PostgreSQL schema migrations.
    *   Chunk agent documentation.
    *   Generate embeddings and upload to Pinecone.
    *   Build the knowledge graph in Neo44j.
    *   Load sample user and conversation data into PostgreSQL.

### Running the Application

1.  **Start Redis and PostgreSQL (if not already running):**
    You can use Docker Compose for this:
    ```bash
    docker-compose up -d redis postgres
    ```

2.  **Start the Celery Worker:**
    In a separate terminal:
    ```bash
    celery -A conversation_service.app.core.celery_app worker --loglevel=info
    ```

3.  **Start the FastAPI Conversation Service:**
    In another terminal:
    ```bash
    uvicorn conversation_service.app.main:app --host 0.0.0.0 --port 8000 --reload
    ```

The API will be accessible at `http://localhost:8000`. You can interact with it using tools like `curl`, Postman, or by visiting `http://localhost:8000/docs` for the interactive OpenAPI documentation.

## Usage

### Chat with the AI

Send a POST request to the `/api/chat` endpoint with a `user_id` and `user_message`. The response will immediately provide a `task_id`.

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/chat" \
-H "Content-Type: application/json" \
-d '{
  "user_id": "user_installer_1",
  "user_message": "What are the common issues with solar panel installation?"
}'
```

**Example Response:**
```json
{
  "task_id": "some-celery-task-id",
  "status": "processing",
  "message": "Your request is being processed. You can check the status later using the task ID."
}
```

### Check Task Status

Use the `task_id` from the chat response to query the status of the AI's processing.

**Example Request:**
```bash
curl -X GET "http://localhost:8000/api/tasks/some-celery-task-id"
```

**Example Response (while processing):**
```json
{
  "task_id": "some-celery-task-id",
  "status": "PENDING",
  "result": null
}
```

**Example Response (after completion):**
```json
{
  "task_id": "some-celery-task-id",
  "status": "SUCCESS",
  "result": "Common issues with solar panel installation include improper wiring, shading, and micro-cracks in panels. Ensuring correct installation practices and regular maintenance can mitigate these problems."
}
```

## Contributing

Contributions are welcome! Please refer to the project's contribution guidelines (if available) for more details.

## License

This project is licensed under the MIT License.
