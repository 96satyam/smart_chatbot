# Utility Form Finder Agent: Troubleshooting

## Introduction
This document provides guidance on common issues and troubleshooting steps for the Utility Form Finder Agent. As a critical tool for locating utility-specific forms, understanding how to diagnose and resolve problems is essential for maintaining efficient solar project workflows.

## Common Issues and Solutions

### 1. Utility Provider Not Identified or Incorrectly Identified
*   **Problem:** The agent fails to identify the utility provider for a given site address, or identifies the wrong one.
*   **Possible Causes:**
    *   **Incomplete/Inaccurate Address:** The `site_location` provided in the request is missing critical details (e.g., zip code), contains typos, or is ambiguous.
    *   **Outdated Service Area Data:** The agent's internal mapping of utility service areas is not current.
    *   **New Utility/Service Area:** A new utility or service area has been established that the agent is not yet aware of.
*   **Solutions:**
    *   **Verify Address Accuracy:** Ensure the `site_location` provided is complete and accurate, including street address, city, state, and zip code.
    *   **Manual Utility Specification (Future):** (Potential future capability) Allow for explicit specification of the utility provider if it's known and the agent struggles to identify it.
    *   **Update Service Area Data:** Report any identified inaccuracies or missing utility service areas to the development team for updates to the agent's internal data.

### 2. Forms Not Discovered for Identified Utility
*   **Problem:** The agent successfully identifies the utility but returns `FORMS_NOT_DISCOVERED` or an empty list of `found_forms`.
*   **Possible Causes:**
    *   **Utility Website Changes:** The utility's website structure, navigation, or the location of its forms has changed, breaking the agent's web scraping or search logic.
    *   **Website Blocking:** The utility's website has implemented measures (e.g., CAPTCHAs, IP blocking) to prevent automated scraping.
    *   **Non-Standard Form Naming:** The forms are named in an unusual way that the agent's keyword search or AI models don't recognize.
    *   **Forms Not Online:** Some utilities, especially smaller ones, may not publish all their forms online or require direct contact.
    *   **Specific Form Type Not Found:** The requested `form_types` are too specific or do not exist for that utility.
*   **Solutions:**
    *   **Review Utility Website Manually:** If forms are not found, a manual check of the utility's website may be necessary to understand the current structure and form locations.
    *   **Update Scraping Logic:** Report broken scraping logic or new website structures to the development team for updates to the web navigation and scraping modules.
    *   **Broaden Search:** If specific `form_types` were provided, try omitting them or using broader terms to see if any forms are discovered.
    *   **Alternative Discovery Methods:** For utilities that block scraping or don't publish forms online, consider integrating with other data sources or providing instructions for manual retrieval.

### 3. Incorrect Form Links or Outdated Forms
*   **Problem:** The agent returns links to forms that are incorrect, lead to broken pages, or are outdated versions.
*   **Possible Causes:**
    *   **Utility Website Updates:** The utility has moved or updated its forms, and the agent's cached links or scraping logic are not yet refreshed.
    *   **Dynamic Content:** The form links are generated dynamically, making them difficult for the agent to consistently capture.
*   **Solutions:**
    *   **Regular Link Validation:** Implement a system to periodically validate the URLs of discovered forms to ensure they are still active and point to the correct documents.
    *   **Version Control for Forms:** If possible, try to extract version numbers or last updated dates from forms to ensure the latest version is always retrieved.
    *   **Feedback Mechanism:** Allow users to report incorrect or outdated links, providing valuable data for agent improvement.

### 4. Slow Form Discovery Times
*   **Problem:** The agent takes an unusually long time to find forms.
*   **Possible Causes:**
    *   **Complex Website Navigation:** The utility's website requires many steps or complex interactions to reach the forms section.
    *   **High Website Latency:** The utility's website itself is slow to respond.
    *   **Agent Resource Constraints:** The server running the agent is experiencing performance bottlenecks.
*   **Solutions:**
    *   **Optimize Web Navigation:** Refine the agent's navigation paths and search strategies for frequently accessed utilities.
    *   **Cache Results:** Implement caching for frequently requested utility forms to reduce repeated web scraping.
    *   **Monitor Agent Resources:** Check the agent's host system for CPU, memory, and network bottlenecks. Scale resources if needed.
    *   **Asynchronous Processing:** For non-real-time requests, consider asynchronous processing to avoid blocking user interactions.

## Reporting Issues
When reporting an issue with the Utility Form Finder Agent, please provide the following information:
*   **Description of the problem:** What happened, and what did you expect to happen?
*   **Steps to reproduce:** How can the issue be consistently replicated?
*   **Error messages/codes:** Any specific error messages or HTTP status codes received.
*   **Input Data:** The `site_location` and `form_types` provided in the request.
*   **Identified Utility:** The utility provider the agent attempted to find forms for (if identified).
*   **Timestamp:** When did the issue occur?
*   **Any relevant logs:** (If accessible) Log entries from the agent or your application.
