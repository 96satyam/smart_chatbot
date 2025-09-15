# Utility Parser Agent: API Documentation

## Introduction
This document provides a comprehensive overview of the API endpoints and data structures used to interact with the Utility Parser Agent. The agent is designed to receive utility bill data, process it, and return structured information for further use within the Solar AI Chatbot ecosystem.

## Base URL
`[Your API Base URL]/utility-parser/v1`

## Authentication
All API requests must be authenticated using an API key or OAuth token, passed in the `Authorization` header.

### Request Headers
*   `Authorization`: `Bearer YOUR_API_KEY_OR_TOKEN` (string, required) - Your authentication token.
*   `Content-Type`: `multipart/form-data` or `application/json` (string, required) - Specifies the format of the request body.
*   `X-Request-ID`: `uuid` (string, optional) - A unique identifier for the request, useful for tracing.

### Response Headers
*   `Content-Type`: `application/json` (string) - The format of the response body.
*   `X-Request-ID`: `uuid` (string) - The unique identifier for the request, echoed back.
*   `X-RateLimit-Limit`: `integer` (string) - The maximum number of requests allowed in a period.
*   `X-RateLimit-Remaining`: `integer` (string) - The number of requests remaining in the current period.
*   `X-RateLimit-Reset`: `timestamp` (string) - The time at which the current rate limit period will reset.

## Endpoints

### 1. Parse Utility Bill
*   **Description:** Submits a utility bill for parsing and extracts relevant data.
*   **Endpoint:** `/parse`
*   **Method:** `POST`
*   **Request Body:**
    *   `Content-Type: multipart/form-data` for file uploads.
    *   `Content-Type: application/json` for base64 encoded files or direct text input.

    ```json
    {
      "file_type": "pdf" | "image" | "text",
      "file_content": "base64_encoded_file_or_raw_text",
      "metadata": {
        "user_id": "uuid",
        "session_id": "uuid",
        "source": "chatbot_ui"
      }
    }
    ```
    *   `file_type` (string, required): The type of the utility bill file. Supported types include `pdf`, `image` (for JPG, PNG), and `text` (for raw text content).
    *   `file_content` (string, required): The base64 encoded content of the file or the raw text content. Max file size: 10MB.
    *   `metadata` (object, optional): Additional contextual information for logging and tracking.
        *   `user_id` (string, uuid): Identifier for the end-user initiating the request.
        *   `session_id` (string, uuid): Identifier for the current user session.
        *   `source` (string): Origin of the request (e.g., "chatbot_ui", "api_client").

*   **Response (200 OK):**
    ```json
    {
      "status": "success",
      "message": "Utility bill parsed successfully.",
      "data": {
        "customer_info": {
          "name": "John Doe",
          "address": "123 Solar St, Sun City, CA 90210",
          "account_number": "123456789"
        },
        "utility_provider": {
          "name": "BrightEnergy",
          "service_address": "123 Solar St, Sun City, CA 90210"
        },
        "billing_period": {
          "start_date": "2023-01-01",
          "end_date": "2023-01-31",
          "days": 31
        },
        "consumption_data": {
          "total_kwh": 1250,
          "peak_demand_kw": 15,
          "off_peak_kwh": 800,
          "on_peak_kwh": 450
        },
        "cost_data": {
          "total_bill_amount": 250.75,
          "cost_per_kwh": 0.20,
          "generation_charges": 180.00,
          "delivery_charges": 70.75,
          "taxes_fees": 0.00
        },
        "rate_structure": {
          "plan_name": "Residential Time-of-Use",
          "details": "Peak: 2-7 PM, Off-Peak: All other times"
        },
        "extracted_text": "Full text extracted from the utility bill..."
      }
    }
    ```
    *   `status` (string): "success" or "error".
    *   `message` (string): A descriptive message.
    *   `data` (object): The structured utility bill information.

*   **Error Responses:**
    *   **400 Bad Request:** Invalid input or missing required fields.
        ```json
        {
          "status": "error",
          "code": "INVALID_INPUT",
          "message": "Invalid file type or content provided."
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
    *   **422 Unprocessable Entity:** The agent failed to extract meaningful data from the provided bill.
        ```json
        {
          "status": "error",
          "code": "PARSING_FAILED",
          "message": "Could not extract sufficient information from the utility bill. Please ensure the bill is clear and readable."
        }
        ```
    *   **500 Internal Server Error:** An unexpected error occurred on the server.
        ```json
        {
          "status": "error",
          "code": "INTERNAL_SERVER_ERROR",
          "message": "An unexpected error occurred. Please try again later."
        }
        ```

## Data Models

### UtilityBillData
The primary output structure for parsed utility bill information.

```json
{
  "customer_info": {
    "name": "string",
    "address": "string",
    "account_number": "string"
  },
  "utility_provider": {
    "name": "string",
    "service_address": "string"
  },
  "billing_period": {
    "start_date": "YYYY-MM-DD",
    "end_date": "YYYY-MM-DD",
    "days": "integer"
  },
  "consumption_data": {
    "total_kwh": "number",
    "peak_demand_kw": "number",
    "off_peak_kwh": "number",
    "on_peak_kwh": "number"
  },
  "cost_data": {
    "total_bill_amount": "number",
    "cost_per_kwh": "number",
    "generation_charges": "number",
    "delivery_charges": "number",
    "taxes_fees": "number"
  },
  "rate_structure": {
    "plan_name": "string",
    "details": "string"
  },
  "extracted_text": "string"
}
```

## Error Codes
*   `INVALID_INPUT`: The request body or parameters are malformed or invalid.
*   `UNAUTHORIZED`: Authentication failed.
*   `PARSING_FAILED`: The agent was unable to extract the required information from the utility bill.
*   `INTERNAL_SERVER_ERROR`: A generic server-side error.

## Best Practices
*   **Provide Clear Bills:** For optimal results, ensure utility bills are clear, well-lit (for images), and high-resolution.
*   **Handle Errors Gracefully:** Implement robust error handling in your application to manage different API responses, especially `PARSING_FAILED`.
*   **Monitor Usage:** Keep track of your API usage to stay within rate limits.

## Version History
*   **v1.0.0 (YYYY-MM-DD):** Initial release with core utility bill parsing capabilities.
</content>
