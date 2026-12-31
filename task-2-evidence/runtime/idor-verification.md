# Record-Level Authorisation Verification

Project: Microfinance Lending Security Lab
Environment: Local Ubuntu WSL2
Date: 31 December 2026
Data: Fictional sample borrower records

## Test setup

A local borrower_access table was created to define borrower ownership.
Two local accounts were used: admin and reviewer.

Borrower 1 was assigned to admin.
Borrower 1 was not assigned to reviewer.

## Test result

Reviewer login response: HTTP 302 (redirect after successful login)

Authenticated reviewer requests:

- GET /borrower/1
  Response: HTTP 200 OK

- GET /api/borrowers/1
  Response: HTTP 200 OK

## Finding

Both routes returned successful responses for a borrower who was
not assigned to the authenticated reviewer.

The application routes do not consult or enforce the borrower_access
ownership mapping.

This demonstrates a record-level authorisation failure in the
local laboratory application.

## Limitations

- Testing was restricted to the local application.
- All borrower records are fictional.
- No real customer data or external system was accessed.
- The ownership mapping was introduced for this verification.
- The test demonstrates missing enforcement in the detail and API
  routes; it does not establish access to any real person's records.
