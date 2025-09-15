# AHJ Rule Checker Agent: Overview

## Introduction
The AHJ (Authority Having Jurisdiction) Rule Checker Agent is a vital component of the Solar AI Chatbot system, designed to ensure that solar installation plans comply with the specific building codes, zoning ordinances, and permitting requirements set forth by local governmental authorities. This agent automates the process of extracting relevant site information from design documents (plansets), retrieving up-to-date AHJ regulations, and cross-referencing them to identify any discrepancies or non-compliance issues.

## Purpose
The primary purpose of the AHJ Rule Checker Agent is to mitigate risks associated with non-compliant solar installations, prevent costly delays in the permitting process, and ensure that all proposed designs adhere to the local AHJ's requirements. By automating this verification process, it significantly reduces manual effort, enhances accuracy, and accelerates the project approval timeline.

## Key Capabilities
*   **Planset Data Extraction:** Extracts critical site-specific information (e.g., address, proposed system details, structural information) from comprehensive solar planset documents.
*   **Local AHJ Identification:** Determines the specific Authority Having Jurisdiction (e.g., city building department, county planning office) based on the extracted site location.
*   **Automated Rule Retrieval:** Scrapes and gathers the latest building codes, zoning ordinances, permitting requirements, and other relevant regulations directly from the identified AHJ's official website or databases.
*   **Compliance Verification:** Compares the details within the planset against the retrieved AHJ rules to identify potential violations, errors, or areas of non-compliance. This includes checking for:
    *   Setback requirements
    *   Height restrictions
    *   Structural load limits
    *   Fire safety codes
    *   Electrical code adherence
    *   Permit application prerequisites
    *   Specific design standards
*   **Discrepancy Reporting:** Generates detailed reports highlighting any identified issues, providing clear explanations and references to the specific AHJ rules that are not being met.
*   **Integration with Design Workflow:** Provides actionable feedback to designers and installers, enabling them to make necessary adjustments before permit submission.

## How it Works
1.  **Input:** A comprehensive planset document (e.g., PDF, CAD file) containing solar design, proposals, and installation information is provided to the agent.
2.  **Information Extraction:** The agent uses advanced document parsing (OCR, NLP) to extract key data points such as site address, proposed system capacity, structural details, and other relevant design parameters.
3.  **AHJ Identification:** Based on the site address, the agent identifies the specific local Authority Having Jurisdiction responsible for that service area.
4.  **Rule Scraping/Retrieval:** The agent accesses the identified AHJ's online resources (website, public databases) to scrape or retrieve the most current building codes, zoning ordinances, and permitting guidelines.
5.  **Verification Logic:** The extracted planset data is then systematically compared against the retrieved AHJ rules using a set of predefined compliance checks and logical rules.
6.  **Report Generation:** A detailed compliance report is generated, outlining any detected issues, their severity, and references to the specific rules violated.
7.  **Output:** The compliance report is made available to the relevant stakeholders (designers, installers) for review and action.

## Integration
The AHJ Rule Checker Agent integrates seamlessly into the solar project lifecycle, particularly with:
*   **Design & Engineering Tools:** Provides early feedback to design teams to ensure compliance from the outset.
*   **Permitting Agents:** Feeds verified compliance data to agents responsible for submitting permit applications.
*   **Project Management Systems:** Updates project status with compliance checks and identified issues.

## Benefits
*   **Risk Reduction:** Minimizes the risk of project rejections and delays due to non-compliance with local codes.
*   **Cost Savings:** Avoids costly rework, resubmission fees, and potential fines.
*   **Accelerated Permitting:** Streamlines the permitting process by ensuring designs meet AHJ requirements upfront.
*   **Enhanced Accuracy:** Automates a complex, detail-oriented task, reducing human error.
*   **Scalability:** Efficiently handles compliance checks for a large volume of projects across diverse AHJ jurisdictions.
*   **Improved Installer Confidence:** Provides assurance that installations adhere to all necessary local regulations.
