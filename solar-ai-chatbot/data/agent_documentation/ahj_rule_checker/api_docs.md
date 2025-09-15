# API Documentation
# AHJ Rule Checker Agent – API Documentation

## Base URL

## Endpoints

### 1. Submit Planset
**POST** `/planset/verify`

- **Description**: Uploads a planset and initiates AHJ compliance verification.
- **Request Body**:
  ```json
  {
    "planset_file": "<base64_encoded_pdf>",
    "project_id": "string"
  }

{
  "status": "processing",
  "project_id": "12345",
  "message": "Planset received. Verification in progress."
}

2. Check Verification Status

GET /planset/status/{project_id}

Description: Retrieves the current status of verification.

Response:

{
  "project_id": "12345",
  "status": "completed",
  "ahj": "City of Los Angeles, CA",
  "rules_checked": 42,
  "compliance_result": "pass",
  "report_url": "https://example.com/reports/12345"
}

3. Get Compliance Report

GET /planset/report/{project_id}

Description: Fetches the detailed compliance report.

Response:

{
  "project_id": "12345",
  "address": "123 Main St, Los Angeles, CA",
  "ahj": "Los Angeles Department of Building and Safety",
  "rules_violated": [
    {
      "rule_id": "LADBS-1001",
      "description": "Maximum rooftop load exceeded",
      "planset_reference": "Page 4, Structural Section"
    }
  ],
  "rules_passed": 41
}


---

### **examples.md**
```markdown
# AHJ Rule Checker Agent – Examples

## Example 1: Valid Planset
**Input**:  
- Address extracted: *123 Main St, Los Angeles, CA*  
- Local AHJ: *Los Angeles Department of Building and Safety*  
- Planset structural and fire safety compliance: ✅  

**Output**:  


Compliance Report: PASS

42 rules checked

0 violations found


---

## Example 2: Planset with Violations
**Input**:  
- Address extracted: *456 Pine Ave, San Diego, CA*  
- Local AHJ: *City of San Diego Development Services Department*  
- Planset shows roof load capacity not meeting AHJ standard.  

**Output**:  


Compliance Report: FAIL

Violations:

Roof load capacity below required minimum.

Missing electrical one-line diagram.


---

## Example 3: Missing Information in Planset
**Input**:  
- Planset missing address field.  

**Output**:  


Compliance Report: ERROR
Reason: Could not extract site address. Please resubmit with a complete planset.