# Utility Form Finder Agent: API Documentation

## Introduction
This document provides a comprehensive overview of the API endpoints and data structures used to interact with the Utility Form Finder Agent. This agent is designed to automate the identification and retrieval of specific utility forms required for solar installation projects.

## Base URL
`[Your API Base URL]/utility-form-finder/v1`

## Authentication
All API requests must be authenticated using an API key or OAuth token, passed in the `Authorization` header.
`Authorization: Bearer YOUR_API_KEY_OR_TOKEN`

## Endpoints

### 1. Find Utility Forms
*   **Description:** Locates and retrieves links to relevant utility forms based on a site address and optional form type.
*   **Endpoint:** `/find-forms`
*   **Method:** `POST`
*   **Request Body:**
    ```json
    {
      "site_location": {
        "address": "string",
        "city": "string",
        "state": "string",
        "zip_code": "string"
      },
      "form_types": ["interconnection_application", "net_metering_agreement", "rebate_form", "permit_supplement"],
      "metadata": {
        "user_id": "uuid",
        "session_id": "uuid",
        "source": "chatbot_ui"
      }
    }
    ```
    *   `site_location` (object, required): Detailed site location information.
        *   `address` (string, required): Street address.
        *   `city` (string, required): City.
        *   `state` (string, required): State (e.g., "CA").
        *   `zip_code` (string, required): Zip code.
    *   `form_types` (array of strings, optional): A list of specific form types to search for. If omitted, the agent will search for common solar-related forms.
        *   `interconnection_application`: Form to apply for connecting a solar system to the grid.
        *   `net_metering_agreement`: Agreement for net metering.
        *   `rebate_form`: Application for utility-specific rebates.
        *   `permit_supplement`: Supplemental forms for local permits.
    *   `metadata` (object, optional): Additional contextual information.

*   **Response (200 OK):**
    ```json
    {
      "status": "success",
      "message": "Utility forms found successfully.",
      "data": {
        "utility_provider": {
          "name": "Local Electric Co.",
          "service_area": "City, State"
        },
        "found_forms": [
          {
            "form_name": "Residential Interconnection Application",
            "form_type": "interconnection_application",
            "url": "https://www.localelectric.com/forms/res-interconnection-app.pdf",
            "description": "Application for connecting residential solar systems to the grid.",
            "last_updated": "2023-08-15"
          },
          {
            "form_name": "Net Metering Agreement Form",
            "form_type": "net_metering_agreement",
            "url": "https://www.localelectric.com/forms/net-metering-agreement.pdf",
            "description": "Agreement for net metering services.",
            "last_updated": "2023-07-01"
          }
        ],
        "unfound_form_types": ["rebate_form"],
        "summary": "Found 2 forms for Local Electric Co. 'Rebate Form' not found."
      }
    }
    ```
    *   `status` (string): "success" or "error".
    *   `message` (string): A descriptive message.
    *   `data` (object): The results of the form search.

*   **Error Responses:**
    *   **400 Bad Request:** Invalid input or missing required fields.
        ```json
        {
          "status": "error",
          "code": "INVALID_INPUT",
          "message": "Invalid site_location or form_types provided."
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
    *   **404 Not Found:** The utility provider for the given address could not be identified.
        ```json
        {
          "status": "error",
          "code": "UTILITY_NOT_FOUND",
          "message": "Could not identify a utility provider for the provided site location."
        }
        ```
    *   **422 Unprocessable Entity:** The agent failed to find any forms for the identified utility or specific form types.
        ```json
        {
          "status": "error",
          "code": "FORMS_NOT_DISCOVERED",
          "message": "No relevant forms could be discovered for the identified utility or specified form types."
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

### SiteLocation
Details about the installation site.
```json
{
  "address": "string",
  "city": "string",
  "state": "string",
  "zip_code": "string"
}
```

### FoundForm
Details of a discovered utility form.
```json
{
  "form_name": "string",
  "form_type": "string",
  "url": "string",
  "description": "string",
  "last_updated": "YYYY-MM-DD"
}
```

## Error Codes
*   `INVALID_INPUT`: The request body or parameters are malformed or invalid.
*   `UNAUTHORIZED`: Authentication failed.
*   `UTILITY_NOT_FOUND`: The utility provider for the given address could not be identified.
*   `FORMS_NOT_DISCOVERED`: No relevant forms could be found for the identified utility or specified types.
*   `INTERNAL_SERVER_ERROR`: A generic server-side error.

## Best Practices
*   **Provide Complete Site Location:** Always include a full and accurate `site_location` to ensure correct utility identification.
*   **Specify `form_types`:** If you are looking for specific forms, provide `form_types` to narrow down the search and improve accuracy.
*   **Handle `FORMS_NOT_DISCOVERED`:** Implement logic to handle cases where forms cannot be found, potentially suggesting manual search or alternative approaches to the user.
*   **Monitor Utility Websites:** Be aware that utility websites and form URLs can change, which might affect the agent's ability to find forms.
