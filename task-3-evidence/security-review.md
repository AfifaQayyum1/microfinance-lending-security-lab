# Task 3 – Security Review

**Project:** Microfinance Lending Security Lab
**Intern:** Afifa Qayyum
**Client:** Ezitech
**Environment:** Local Ubuntu WSL2 lab

## Scope

All testing used the local sample application and fictional records. No real customer data or external systems were accessed.

## 1. Session Security

The fixed application uses:
- HttpOnly = True
- Secure = True
- SameSite = Lax

The local test client confirmed these cookie settings. The application login page returned HTTP 200 during the local HTTPS smoke test.

## 2. Authorization

Ownership checks restrict dashboard, borrower detail, and API records to the authenticated user's assigned borrowers.

Retest results:
- Assigned borrower dashboard: PASS
- Access to another user's borrower detail: HTTP 403
- Access to another user's borrower API record: HTTP 403

## 3. SQL Query Verification

The dashboard search uses parameterized SQL and passes the search value separately. Normal search worked, and injection-looking input was treated as a literal search value.

SQL injection was not demonstrated in the original assessment, so this is recorded as verification of parameterized query handling, not as a confirmed vulnerability fix.

## 4. Application Secret

The hardcoded fallback secret was removed from the current application code. The application loads LAB_SECRET_KEY from local configuration and refuses to start if it is missing.

The local key was rotated and verified without displaying its value. The .env file is excluded from Git and has restricted local permissions.

**Git history limitation:** An earlier commit contained the historical hardcoded secret. It remains in repository history; history rewriting and complete removal have not been performed. Administrator password rotation has not been confirmed.

## 5. Accepted Trade-off

Secure=True requires HTTPS for the session cookie to be sent. Local development therefore uses HTTPS and a self-signed certificate, which can cause a browser trust warning. This inconvenience is accepted rather than weakening the cookie setting.

## 6. Evidence

- task-3-evidence/session-security-test.md
- task-3-evidence/authorization-tests.md
- task-3-evidence/sql-injection-test.md

## 7. Overall Result

Session cookie settings, borrower ownership checks, and parameterized search handling passed the documented local retests. Current application secret management was improved and the local key was rotated.

Historical secret exposure in Git history and unconfirmed administrator password rotation remain limitations. This review does not claim a production security assessment.
