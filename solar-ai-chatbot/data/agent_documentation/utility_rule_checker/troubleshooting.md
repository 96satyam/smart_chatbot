# Utility Rule Checker Agent: Troubleshooting

## Introduction
This document provides guidance on common issues and troubleshooting steps for the Utility Rule Checker Agent. Understanding how to diagnose and resolve problems is essential for ensuring accurate compliance checks and smooth solar project workflows.

## Common Issues and Solutions

### 1. Planset Data Extraction Fails or is Incomplete
*   **Problem:** The agent returns an error indicating it could not process the planset, or key information (e.g., site address, system capacity) is missing from the extracted data.
*   **Possible Causes:**
    *   **Poor Quality Planset:** The uploaded planset document is blurry, low-resolution, heavily scanned, or in a non-standard, image-only format that OCR struggles with.
    *   **Unsupported File Format:** The planset is in a format not supported by the agent's document parsing capabilities (e.g., a proprietary CAD format without proper conversion).
    *   **Complex Document Layout:** The planset has an unusually complex layout, non-standard tables, or highly graphical content that hinders automated data extraction.
*   **Solutions:**
    *   **Improve Planset Quality:**
        *   Request a clearer, higher-resolution digital PDF version of the planset.
        *   Ensure text is searchable within the PDF, not just images of text.
        *   If providing an image, ensure it's well-lit, flat, and high-resolution.
    *   **Verify Supported Formats:** Confirm that the file type (PDF, common image formats) is officially supported. If it's a CAD file, ensure it's converted to a readable format like PDF before submission.
    *   **Manual Data Input:** If site location or other critical data cannot be extracted, provide it explicitly in the API request's `site_location` parameter.
    *   **Report Layout Issues:** If a specific planset layout consistently causes issues, report it to the development team with a sample document for model improvement.

### 2. Incorrect Utility Identification
*   **Problem:** The agent identifies the wrong utility provider for a given site location.
*   **Possible Causes:**
    *   **Ambiguous Address:** The provided or extracted site address is incomplete, misspelled, or ambiguous, leading to incorrect geocoding or service area mapping.
    *   **Overlapping Service Areas:** The site is located in an area where multiple utility providers have overlapping or adjacent service territories.
    *   **Outdated Service Area Data:** The agent's internal mapping of utility service areas is outdated.
*   **Solutions:**
    *   **Provide Precise Address:** Ensure the `site_location` in the API request is as complete and accurate as possible (full address, city, state, zip code).
    *   **Manual Override:** If the utility is known, consider an API extension to allow explicit utility provider specification.
    *   **Update Service Area Data:** Report any identified inaccuracies in utility service area mapping to the development team for updates.

### 3. Failure to Retrieve Utility Rules
*   **Problem:** The agent cannot find or scrape the rules and regulations for the identified utility, resulting in an incomplete compliance check.
*   **Possible Causes:**
    *   **Utility Website Changes:** The utility's website structure or URL for regulations has changed, breaking the scraping logic.
    *   **Website Blocking:** The utility's website has implemented measures to block automated scraping.
    *   **No Online Rules:** Some smaller utilities may not have comprehensive rules published online in an easily accessible format.
    *   **Network Issues:** The agent's server has network connectivity issues preventing access to external websites.
*   **Solutions:**
    *   **Manual Rule Provision:** In cases where scraping fails, consider a mechanism to manually upload or provide utility rule documents.
    *   **Update Scraping Logic:** Report broken scraping logic to the development team for updates to the web scraping modules.
    *   **Alternative Data Sources:** Explore official utility databases or industry resources for rule retrieval if direct scraping is problematic.
    *   **Network Diagnostics:** Check network connectivity from the agent's host to the utility websites.

### 4. Incorrect Compliance Verification Results
*   **Problem:** The agent incorrectly flags a compliant design as non-compliant, or misses a non-compliant aspect.
*   **Possible Causes:**
    *   **Misinterpretation of Rules:** The agent's rule interpretation logic has a flaw or misunderstands a nuance in the utility's regulations.
    *   **Outdated Rules:** The rules retrieved by the agent are not the most current version.
    *   **Planset Data Misinterpretation:** The agent incorrectly extracted a value from the planset, leading to a false positive/negative.
    *   **Complex Rule Interactions:** Some rules have complex dependencies or exceptions that the agent's logic doesn't fully capture.
*   **Solutions:**
    *   **Detailed Rule Review:** For flagged issues, manually review the planset and the referenced utility rule to understand the discrepancy.
    *   **Feedback Loop:** Provide a feedback mechanism for users to flag incorrect compliance results. This data is crucial for refining the agent's verification logic.
    *   **Regular Rule Updates:** Ensure the agent's rule retrieval mechanism is frequently updated to fetch the latest regulations.
    *   **Refine Verification Logic:** Work with the development team to refine the agent's compliance logic, especially for complex or frequently missed rules.

## Reporting Issues
When reporting an issue with the Utility Rule Checker Agent, please provide the following information:
*   **Description of the problem:** What happened, and what did you expect to happen?
*   **Steps to reproduce:** How can the issue be consistently replicated?
*   **Error messages/codes:** Any specific error messages or HTTP status codes received.
*   **Input Data:** (If sensitive, describe generally) The planset file type, content characteristics, and `site_location` provided.
*   **Identified Utility:** The utility provider the agent attempted to check rules for.
*   **Timestamp:** When did the issue occur?
*   **Any relevant logs:** (If accessible) Log entries from the agent or your application.
