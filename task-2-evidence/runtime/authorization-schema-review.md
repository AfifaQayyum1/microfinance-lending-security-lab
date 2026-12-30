# Authorization Schema Review

Project: Microfinance Lending Security Lab
Environment: Local Ubuntu WSL2
Data: Fictional sample records

## Observations

- The users table contains id, username, and password_hash.
- No role field was identified in the users table.
- The borrowers table contains borrower information but no user_id or owner field.
- The repayments table references borrowers through borrower_id.
- Borrower detail and API routes require authentication.
- Separate borrower-level authorization checks were not identified in the reviewed routes.

## Assessment limitation

The current schema does not define borrower ownership or user roles. Therefore, record-level authorization requirements cannot be validated against an established ownership policy.

This is a code and design review observation, not proof of an independently exploited IDOR.

## Scope

Review was limited to the local application and fictional sample data.
