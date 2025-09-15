# Utility Parser Agent: Troubleshooting

## Introduction
This document provides guidance on common issues and troubleshooting steps for the Utility Parser Agent. If you encounter problems while using the agent, refer to this guide for potential solutions.

## Common Issues and Solutions

### 1. Parsing Fails or Returns Incomplete Data
*   **Problem:** The agent returns a `PARSING_FAILED` error or the extracted data is missing key information.
*   **Possible Causes:**
    *   **Poor Quality Bill:** The uploaded utility bill is blurry, low-resolution, heavily creased, or has complex, non-standard formatting.
    *   **Unsupported Format:** The file format is not adequately supported (e.g., a highly stylized image that OCR struggles with).
    *   **Language Barrier:** The bill is in a language not supported by the underlying OCR/NLP models.
    *   **New Bill Layout:** The utility provider has recently changed their bill layout, and the agent's models have not yet been updated to recognize the new structure.
*   **Solutions:**
    *   **Improve Bill Quality:**
        *   Request a clearer, higher-resolution scan or photograph of the bill.
        *   If possible, obtain a digital PDF version directly from the utility provider.
        *   Ensure the bill is well-lit and flat if taking a photo.
    *   **Verify Supported Formats:** Confirm that the file type (PDF, common image formats like JPG/PNG) is officially supported.
    *   **Manual Review:** If critical data is consistently missed, a manual review of the bill may be necessary to identify patterns or unique elements that the agent is not yet trained to recognize.
    *   **Report New Layouts:** If a new bill layout is suspected, report it to the development team with a sample bill for model retraining.

### 2. Incorrect Data Extraction
*   **Problem:** The agent extracts data, but some fields are incorrect (e.g., wrong kWh value, incorrect address).
*   **Possible Causes:**
    *   **Ambiguous Text:** The bill contains text that can be misinterpreted by the OCR or NLP models (e.g., similar-looking numbers, text near the actual data point).
    *   **Regional Variations:** Different utility providers use similar terms for different data points, leading to confusion.
    *   **Model Drift:** Over time, the agent's models may experience drift, leading to decreased accuracy on certain types of bills.
*   **Solutions:**
    *   **Cross-Verification:** Implement a mechanism to cross-verify extracted data with other sources or user input where possible.
    *   **Feedback Loop:** Provide a feedback mechanism for users to flag incorrect extractions. This data is invaluable for retraining and improving the agent's accuracy.
    *   **Review Confidence Scores:** If the agent provides confidence scores for extracted fields, investigate fields with low confidence.
    *   **Specific Examples for Retraining:** Collect examples of incorrectly parsed bills and provide them to the development team for targeted model improvements.

### 3. Slow Processing Times
*   **Problem:** The agent takes an unusually long time to process a utility bill.
*   **Possible Causes:**
    *   **Large File Size:** Very large PDF or high-resolution image files require more processing power and time.
    *   **Complex Bill Structure:** Bills with many pages, intricate tables, or dense text can increase processing time.
    *   **System Load:** High concurrent usage of the agent or underlying infrastructure can lead to slower performance.
    *   **Resource Constraints:** The server running the agent may be experiencing CPU, memory, or I/O bottlenecks.
*   **Solutions:**
    *   **Optimize File Size:** Advise users to compress large files before uploading, if feasible without losing readability.
    *   **Monitor System Resources:** Check the agent's host system for resource utilization (CPU, RAM, disk I/O). Scale up resources if necessary.
    *   **Load Balancing:** If running multiple instances, ensure load balancing is effectively distributing requests.
    *   **Asynchronous Processing:** For very large or complex bills, consider implementing asynchronous processing with status updates to the user.

### 4. Authentication Errors
*   **Problem:** API requests return a `401 Unauthorized` error.
*   **Possible Causes:**
    *   **Missing/Invalid API Key:** The `Authorization` header is missing, malformed, or contains an incorrect API key/token.
    *   **Expired Token:** The OAuth token has expired.
*   **Solutions:**
    *   **Verify Credentials:** Double-check that the API key or token is correct and properly included in the `Authorization` header.
    *   **Refresh Token:** If using OAuth, ensure the token is refreshed before it expires.
    *   **Contact Support:** If credentials are confirmed correct and the issue persists, contact API support.

## Reporting Issues
When reporting an issue, please provide the following information:
*   **Description of the problem:** What happened, and what did you expect to happen?
*   **Steps to reproduce:** How can the issue be consistently replicated?
*   **Error messages/codes:** Any specific error messages or HTTP status codes received.
*   **Input data:** (If sensitive, describe generally) The type and characteristics of the utility bill that caused the issue.
*   **Timestamp:** When did the issue occur?
*   **Any relevant logs:** (If accessible) Log entries from the agent or your application.

## Technical Considerations for Troubleshooting
*   **Logging and Monitoring:** Ensure comprehensive logging is enabled for the Utility Parser Agent, capturing input, output, intermediate processing steps, and any errors. Integrate with monitoring tools to track performance metrics (e.g., processing time, error rates, accuracy).
*   **Version Control:** Keep track of the versions of OCR engines, NLP models, and rule sets used by the agent. This helps in identifying if a recent update introduced a regression.
*   **Data Anonymization:** When collecting sample bills for retraining or debugging, ensure all sensitive customer information is properly anonymized or redacted to comply with privacy regulations.
*   **Environment Consistency:** Verify that the development, staging, and production environments for the agent are consistent in terms of dependencies, configurations, and resource allocations.
*   **External Dependencies:** Be aware of the status and performance of external services the agent relies on (e.g., cloud OCR APIs, external NLP libraries).
</content>
