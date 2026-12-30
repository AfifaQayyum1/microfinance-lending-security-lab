# Task 2 – Security Testing Evidence Log

**Project:** Microfinance Lending Security Lab  
**Author:** Afifa Qayyum  
**Date:** 30 December 2026  
**Environment:** Local Ubuntu WSL2  
**Application:** Flask + SQLite  
**Data:** Fictional borrower records only

## Testing Scope

All testing is restricted to the locally hosted application.
No external systems or real borrower data are involved.

## Evidence Log

### E01 – Test User Login
- Status: Completed
- Application accessed through the local browser.
- Test account login completed successfully.
- Authenticated session established.
- Session cookie value is not recorded.

### E02 – Dashboard Exposure
- Status: Completed
- Visible borrower records: 25
- Dashboard displays borrower identity numbers and bank account details.
- No per-user borrower filtering is visible.
- Evidence: dashboard-exposure.png

### E01 – Test User Login
- Status: Completed
- Application accessed through the local browser.
- Test account login completed successfully.
- Authenticated session established.
- Session cookie value is not recorded.

### E02 – Dashboard Exposure
- Status: Completed
- Visible borrower records: 25
- Dashboard displays borrower identity numbers and bank account details.
- No per-user borrower filtering is visible.
- Evidence: dashboard-exposure.png### E03 – API Access Review
- Status: Pending
- Record the API endpoint requested.
- Record the authenticated test-user context.
- Record the HTTP response status.
- Save a screenshot with sensitive values redacted.

### E03 – API Access Review
- Status: Completed
- Endpoint: /api/borrowers/2
- Session: Authenticated test-user session
- HTTP response: 200 OK
- Result: Borrower 2 JSON record returned successfully.
- Exposed fields: Full name, identity number, phone,
  bank account, loan information and repayment history.
- Cookie value: Not recorded.
- Observation: API does not perform borrower-level
  authorisation checks.

### E04 – Borrower Detail Exposure
- Status: Completed
- Page: /borrower/2
- Borrower: Fictional test record (ID 2)
- Visible fields:
  - Full name
  - Identity number
  - Phone number
  - Bank name
  - Bank account
  - Loan amount and status
  - Repayment history
- Observation: Borrower details are displayed without
  a borrower-level ownership check.
- Evidence: borrower-detail.png

## Security Observations

1. The dashboard displays borrower identity and bank account information.
2. The borrower detail page displays additional personal information.
3. The API route requires login but does not implement borrower-level authorisation.

## Evidence Files

Evidence screenshots and test observations will be added as testing progresses.
