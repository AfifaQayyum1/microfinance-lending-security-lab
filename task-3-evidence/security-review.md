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

The SQL queries inspected in `fixed_app.py` use parameterized values, including login, borrower registration, dashboard search and counts, ownership checks, borrower detail, and API repayment queries.

Normal borrower search passed. Injection-looking input was treated as literal search text, with no unauthorized extra rows returned in the temporary test database.

SQL injection was not demonstrated in the original assessment. This is therefore recorded as parameterized-query verification and regression testing, not as a confirmed vulnerability fix.

Additional query review and test details are documented in `task-3-evidence/sql-injection-test.md`.
- task-3-evidence/secret-management-test.md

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
- task-3-evidence/secret-management-test.md

## 7. Overall Result

Session cookie settings, borrower ownership checks, and parameterized search handling passed the documented local retests. Current application secret management was improved and the local key was rotated.

Historical secret exposure in Git history and unconfirmed administrator password rotation remain limitations. This review does not claim a production security assessment.

## 8. Fix Commit and Retest Mapping

| Finding or control | Fix commit | Retest evidence | Result |
|---|---|---|---|
| Session cookie security settings | `0feef04` | `cfa5bf3` | PASS |
| Dashboard ownership filtering | `4909011` | `04bfdff` | PASS |
| Borrower detail ownership check | `4909011` | `04bfdff` | PASS |
| Borrower API ownership check | `4909011` | `04bfdff` | PASS |
| Parameterized SQL query handling | Already present in inspected code | `6b4a4b4`, `4ebe563` | VERIFIED |
| Hardcoded application secret removal | `1b1fc90` | Local configuration and startup checks | PASS |

The SQL query handling was verified, not recorded as a confirmed vulnerability fix.

The local secret was rotated separately because `.env` is excluded from Git. The historical secret remains in Git history; repository history cleanup has not been performed.
