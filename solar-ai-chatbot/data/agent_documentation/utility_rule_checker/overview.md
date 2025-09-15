# Utility Rule Checker Agent: Overview

## Introduction
The Utility Rule Checker Agent is a critical component of the Solar AI Chatbot system, designed to ensure that solar installation plans comply with the specific rules and regulations of local utility providers. This agent automates the process of extracting relevant site information from design documents (plansets), retrieving up-to-date utility regulations, and cross-referencing them to identify any discrepancies or non-compliance issues.

## Purpose
The primary purpose of the Utility Rule Checker Agent is to mitigate risks associated with non-compliant solar installations, prevent costly delays, and ensure that all proposed designs adhere to the local utility's requirements. By automating this verification process, it significantly reduces manual effort, enhances accuracy, and accelerates the project approval timeline.

## Key Capabilities
*   **Planset Data Extraction:** Extracts critical site-specific information (e.g., address, utility service area, proposed system details) from comprehensive solar planset documents.
*   **Local Utility Identification:** Determines the specific utility provider based on the extracted site location.
*   **Automated Rule Retrieval:** Scrapes and gathers the latest rules, regulations, interconnection requirements, and tariff structures directly from the identified local utility's official website or databases.
*   **Compliance Verification:** Compares the details within the planset against the retrieved utility rules to identify potential violations, errors, or areas of non-compliance. This includes checking for:
    *   System size limitations
    *   Interconnection requirements
    *   Metering specifications
    *   Permitting prerequisites
    *   Specific equipment certifications
    *   Tariff eligibility
*   **Discrepancy Reporting:** Generates detailed reports highlighting any identified issues, providing clear explanations and references to the specific utility rules that are not being met.
*   **Integration with Design Workflow:** Provides actionable feedback to designers and installers, enabling them to make necessary adjustments before submission.

## How it Works
1.  **Input:** A comprehensive planset document (e.g., PDF, CAD file) containing solar design, proposals, and installation information is provided to the agent.
2.  **Information Extraction:** The agent uses advanced document parsing (OCR, NLP) to extract key data points such as site address, proposed system capacity, inverter types, and other relevant design parameters.
3.  **Utility Identification:** Based on the site address, the agent identifies the specific local utility provider responsible for that service area.
4.  **Rule Scraping/Retrieval:** The agent accesses the identified utility's online resources (website, public databases) to scrape or retrieve the most current rules, regulations, and interconnection guidelines.
5.  **Verification Logic:** The extracted planset data is then systematically compared against the retrieved utility rules using a set of predefined compliance checks and logical rules.
6.  **Report Generation:** A detailed compliance report is generated, outlining any detected issues, their severity, and references to the specific rules violated.
7.  **Output:** The compliance report is made available to the relevant stakeholders (designers, installers) for review and action.

## Integration
The Utility Rule Checker Agent integrates seamlessly into the solar project lifecycle, particularly with:
*   **Design & Engineering Tools:** Provides early feedback to design teams to ensure compliance from the outset.
*   **Permitting & Interconnection Agents:** Feeds verified compliance data to agents responsible for submitting permit applications and interconnection requests.
*   **Project Management Systems:** Updates project status with compliance checks and identified issues.

## Benefits
*   **Risk Reduction:** Minimizes the risk of project rejections and delays due to non-compliance.
*   **Cost Savings:** Avoids costly rework, resubmission fees, and potential fines.
*   **Accelerated Approvals:** Streamlines the approval process by ensuring designs meet utility requirements upfront.
*   **Enhanced Accuracy:** Automates a complex, detail-oriented task, reducing human error.
*   **Scalability:** Efficiently handles compliance checks for a large volume of projects across diverse utility jurisdictions.
*   **Improved Installer Confidence:** Provides assurance that installations adhere to all necessary regulations.
