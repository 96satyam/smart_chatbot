# LLM Gateway Agent: API Documentation

## Introduction
This document details the API endpoints and data structures for interacting with the LLM Gateway Agent. This agent provides a centralized interface for all Large Language Model (LLM) and embedding generation services within the Solar AI Chatbot ecosystem, enabling dynamic model selection, prompt optimization, and consistent embedding generation.

## Base URL
`[Your API Base URL]/llm-gateway/v1`

## Authentication
All API requests must be authenticated using an API key or OAuth token, passed in the `Authorization` header.
`Authorization: Bearer YOUR_API_KEY_OR_TOKEN`

## Endpoints

### 1. Generate Text (Chat Completion)
*   **Description:** Sends a prompt to the LLM Gateway for text generation or chat completion. The gateway dynamically selects the best LLM.
*   **Endpoint:** `/generate-text`
*   **Method:** `POST`
*   **Request Body:**
    ```json
    {
      "agent_id": "string",
      "prompt": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"}
      ],
      "model_preferences": {
        "preferred_model": "gpt-4" | "gemini-pro" | "default",
        "max_tokens": 150,
        "temperature": 0.7,
        "top_p": 1.0,
        "stream": false
      },
      "metadata": {
        "user_id": "uuid",
        "session_id": "uuid",
        "source": "chatbot_ui"
      }
    }
    ```
    *   `agent_id` (string, required): Identifier of the agent making the request (e.g., "utility_parser", "proposal_generator"). Used for logging and potentially model routing.
    *   `prompt` (array of objects, required): The conversation history or prompt messages in a standardized format.
    *   `model_preferences` (object, optional): Preferences for model selection and generation parameters.
        *   `preferred_model` (string, optional): Hint for a specific model. Gateway may override based on policy.
        *   `max_tokens` (integer, optional): Maximum number of tokens to generate.
        *   `temperature` (number, optional): Sampling temperature.
        *   `top_p` (number, optional): Nucleus sampling parameter.
        *   `stream` (boolean, optional): If true, response will be streamed.
    *   `metadata` (object, optional): Additional contextual information.

*   **Response (200 OK):**
    ```json
    {
      "status": "success",
      "message": "Text generated successfully.",
      "data": {
        "generated_text": "The capital of France is Paris.",
        "model_used": "gpt-4",
        "token_usage": {
          "prompt_tokens": 15,
          "completion_tokens": 7,
          "total_tokens": 22
        }
      }
    }
    ```
    *   `status` (string): "success" or "error".
    *   `message` (string): A descriptive message.
    *   `data` (object): The generated text and model details.

### 2. Generate Embeddings
*   **Description:** Generates vector embeddings for a given text input.
*   **Endpoint:** `/generate-embeddings`
*   **Method:** `POST`
*   **Request Body:**
    ```json
    {
      "agent_id": "string",
      "text": "string" | ["string", "string"],
      "metadata": {
        "user_id": "uuid",
        "session_id": "uuid",
        "source": "knowledge_base_ingestion"
      }
    }
    ```
    *   `agent_id` (string, required): Identifier of the agent making the request.
    *   `text` (string or array of strings, required): The text or list of texts to generate embeddings for.
    *   `metadata` (object, optional): Additional contextual information.

*   **Response (200 OK):**
    ```json
    {
      "status": "success",
      "message": "Embeddings generated successfully.",
      "data": {
        "embeddings": [
          [0.123, 0.456, ..., 0.789],
          [0.987, 0.654, ..., 0.321]
        ],
        "model_used": "text-embedding-ada-002",
        "token_usage": {
          "prompt_tokens": 20,
          "total_tokens": 20
        }
      }
    }
    ```
    *   `status` (string): "success" or "error".
    *   `message` (string): A descriptive message.
    *   `data` (object): The generated embeddings and model details.

*   **Error Responses (Common to all endpoints):**
    *   **400 Bad Request:** Invalid input or missing required fields.
        ```json
        {
          "status": "error",
          "code": "INVALID_INPUT",
          "message": "Invalid prompt format or missing agent_id."
        }
        ```
    *   **401 Unauthorized:** Missing or invalid authentication credentials.
        ```json
        {
          "status": "error",
          "code": "UNAUTHORIZED",
          "message": "Authentication required or invalid credentials."
        }
        ```
    *   **429 Too Many Requests:** Rate limit exceeded.
        ```json
        {
          "status": "error",
          "code": "RATE_LIMIT_EXCEEDED",
          "message": "Too many requests. Please try again later."
        }
        ```
    *   **500 Internal Server Error:** An unexpected error occurred on the server or with the upstream LLM provider.
        ```json
        {
          "status": "error",
          "code": "LLM_SERVICE_ERROR",
          "message": "An error occurred with the LLM provider or internal gateway processing."
        }
        ```
    *   **503 Service Unavailable:** No suitable LLM model or provider is currently available.
        ```json
        {
          "status": "error",
          "code": "NO_LLM_AVAILABLE",
          "message": "No LLM model could process the request at this time."
        }
        ```

## Data Models

### Message
Standardized format for prompt messages.
```json
{
  "role": "system" | "user" | "assistant",
  "content": "string"
}
```

### ModelPreferences
Optional parameters for LLM interaction.
```json
{
  "preferred_model": "string",
  "max_tokens": "integer",
  "temperature": "number",
  "top_p": "number",
  "stream": "boolean"
}
```

### TokenUsage
Details on token consumption.
```json
{
  "prompt_tokens": "integer",
  "completion_tokens": "integer",
  "total_tokens": "integer"
}
```

## Error Codes
*   `INVALID_INPUT`: The request body or parameters are malformed or invalid.
*   `UNAUTHORIZED`: Authentication failed.
*   `RATE_LIMIT_EXCEEDED`: The API rate limit has been reached.
*   `LLM_SERVICE_ERROR`: An error occurred with the underlying LLM provider or during gateway processing.
*   `NO_LLM_AVAILABLE`: No suitable LLM model could be found or was available to process the request.

## Best Practices
*   **Specify `agent_id`:** Always include a meaningful `agent_id` to help with logging, monitoring, and potential model routing policies.
*   **Handle Errors Gracefully:** Implement robust error handling, especially for `LLM_SERVICE_ERROR` and `NO_LLM_AVAILABLE`, to provide fallback experiences to users.
*   **Monitor Token Usage:** Keep an eye on `token_usage` in responses for cost optimization.
*   **Experiment with `model_preferences`:** Use `model_preferences` to fine-tune LLM behavior for specific tasks, but be aware the gateway may override for system-wide optimization.
