# Troubleshooting
# AHJ Rule Checker Agent – Troubleshooting Guide

## Common Issues & Fixes

### 1. Address Not Extracted
- **Symptom**: Error: "Could not extract site address."
- **Cause**: Planset missing required address field or OCR failure on scanned PDF.
- **Fix**: Ensure the address is present and clearly written. Use machine-readable PDFs.

---

### 2. AHJ Not Found
- **Symptom**: "No matching AHJ for given address."
- **Cause**: Address lookup failed or jurisdiction data unavailable.
- **Fix**: Verify the address format. Update jurisdiction database if missing.

---

### 3. Incomplete Rule Scraping
- **Symptom**: Compliance check misses certain rules.
- **Cause**: AHJ website structure changed.
- **Fix**: Update scraping logic or fallback to cached regulations.

---

### 4. False Violations
- **Symptom**: Planset flagged incorrectly.
- **Cause**: NLP misinterpretation or outdated AHJ rules.
- **Fix**: Review extracted text manually. Re-run after updating AHJ rules.

---

### 5. Long Processing Times
- **Symptom**: Verification stuck at "processing."
- **Cause**: Large planset file or slow AHJ site response.
- **Fix**: Retry with optimized PDF. Use async mode for large projects.

---

## Support
If issues persist, contact support with:
- Project ID
- Planset file
- AHJ name
- Error logs
