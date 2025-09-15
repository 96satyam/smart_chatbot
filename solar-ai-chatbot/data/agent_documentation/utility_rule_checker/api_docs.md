# Utility Rule Checker Agent: API Documentation

## Introduction
This document provides a comprehensive overview of the API endpoints and data structures used to interact with the Utility Rule Checker Agent. This agent is designed to automate the process of verifying solar installation plans (plansets) against the specific rules and regulations of local utility providers.

## Base URL
`[Your API Base URL]/utility-rule-checker/v1`

## Authentication
All API requests must be authenticated using an API key or OAuth token, passed in the `Authorization` header.
`Authorization: Bearer YOUR_API_KEY_OR_TOKEN`

## Endpoints

### 1. Check Planset Compliance
*   **Description:** Submits a solar planset document for compliance verification against local utility rules.
*   **Endpoint:** `/check-compliance`
*   **Method:** `POST`
*   **Request Body:**
    *   `Content-Type: multipart/form-data` for file uploads.
    *   `Content-Type: application/json` for base64 encoded files.

    ```json
    {
      "planset_file_type": "pdf" | "image" | "cad",
      "planset_file_content": "base64_encoded_planset_file",
      "site_location": {
        "address": "string",
        "city": "string",
        "state": "string",
        "zip_code": "string"
      },
      "metadata": {
        "project_id": "uuid",
        "designer_id": "uuid",
        "source": "design_tool"
      }
    }
    ```
    *   `planset_file_type` (string, required): The type of the planset file.
    *   `planset_file_content` (string, required): The base64 encoded content of the planset file.
    *   `site_location` (object, optional): Detailed site location information. If not provided, the agent will attempt to extract it from the planset.
    *   `metadata` (object, optional): Additional contextual information.

*   **Response (200 OK):**
    ```json
    {
      "status": "success",
      "message": "Planset compliance check completed.",
      "data": {
        "compliance_status": "compliant" | "non_compliant" | "review_required",
        "utility_provider": {
          "name": "Local Electric Co.",
          "service_area": "City, State"
        },
        "issues": [
          {
            "rule_category": "Interconnection Requirements",
            "rule_id": "IEC-2.1.4",
            "description": "System size exceeds maximum allowed for residential interconnection (10 kW limit, proposed 12 kW).",
            "severity": "critical",
            "planset_reference": "Page 5, System Design Section",
            "utility_rule_reference": "https://www.localelectric.com/interconnection-rules#IEC-2.1.4"
          },
          {
            "rule_category": "Metering Specifications",
            "rule_id": "MET-3.2",
            "description": "Proposed meter type 'SmartMeter-X' is not approved for net metering in this service area.",
            "severity": "high",
            "planset_reference": "Page 7, Equipment List",
            "utility_rule_reference": "https://www.localelectric.com/metering-standards#MET-3.2"
          }
        ],
        "summary": "2 critical issues found. System size and meter type are non-compliant.",
        "extracted_planset_data": {
          "system_capacity_kw": 12,
          "inverter_model": "SolarMax 10000",
          "meter_type": "SmartMeter-X",
          "site_address": "123 Solar Ave, Sun City, CA 90210"
        }
      }
    }
    ```
    *   `status` (string): "success" or "error".
    *   `message` (string): A descriptive message.
    *   `data` (object): The compliance check results.

*   **Error Responses:**
    *   **400 Bad Request:** Invalid input or missing required fields.
        ```json
        {
          "status": "error",
          "code": "INVALID_INPUT",
          "message": "Invalid planset file or missing site location."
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
    *   **422 Unprocessable Entity:** The agent failed to extract meaningful data from the planset or retrieve utility rules.
        ```json
        {
          "status": "error",
          "code": "PROCESSING_FAILED",
          "message": "Could not process the planset or retrieve utility rules. Ensure the document is clear and the site location is valid."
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

### ComplianceIssue
Details of a detected compliance issue.
```json
{
  "rule_category": "string",
  "rule_id": "string",
  "description": "string",
  "severity": "critical" | "high" | "medium" | "low",
  "planset_reference": "string",
  "utility_rule_reference": "string"
}
```

### ExtractedPlansetData
Key data points extracted from the planset.
```json
{
  "system_capacity_kw": "number",
  "inverter_model": "string",
  "meter_type": "string",
  "site_address": "string"
  // ... other relevant extracted data
}
```

## Error Codes
*   `INVALID_INPUT`: The request body or parameters are malformed or invalid.
*   `UNAUTHORIZED`: Authentication failed.
*   `PROCESSING_FAILED`: The agent was unable to extract information from the planset or retrieve utility rules.
*   `INTERNAL_SERVER_ERROR`: A generic server-side error.

## Best Practices
*   **Provide Clear Plansets:** For optimal results, ensure planset documents are clear, high-resolution, and in a standard format (e.g., searchable PDF).
*   **Include Site Location:** While the agent attempts to extract site location, providing it explicitly in the request body can improve accuracy and speed.
*   **Handle Issues Gracefully:** Implement robust error handling and a workflow to address `non_compliant` or `review_required` statuses.
*   **Monitor Utility Rule Changes:** Be aware that utility rules can change, and the agent relies on up-to-date information.
