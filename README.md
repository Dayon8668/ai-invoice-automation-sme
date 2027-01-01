# AI Invoice Automation for SMEs
## Live Demo
https://ai-invoice-automation-sme.streamlit.app

AI-powered system to automate invoice processing for small and medium businesses.

## Problem
Small businesses manually enter invoice data into Excel. This is slow and creates errors in totals, tax, and duplicate payments.

## Solution
Paste invoice text and the system automatically:
- Extracts invoice number, date, and company
- Extracts subtotal, tax, and total
- Validates if subtotal + tax = total
- Flags mismatch errors
- Exports clean data to CSV / Excel

## Tech Stack
- Python
- Streamlit
- Pandas
- Regular Expressions for document parsing

## Example Input
Invoice No: INV-001
Date: 2027-01-01
Company: ABC Ltd
Subtotal: 1000
Tax: 200
Total: 1200

## Future Work
- PDF and image upload with OCR
- Duplicate invoice detection
- Google Sheets integration
- LLM-based extraction for unstructured invoices

## Author
Deepranjan Singh
Business Informatics, Vladimir State University
ORCID: https://orcid.org/0009-0007-8321-924X
