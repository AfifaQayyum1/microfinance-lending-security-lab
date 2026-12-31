# Before and After Security Comparison

**Project:** Microfinance Lending Security Lab
**Environment:** Local Ubuntu WSL2
**Application:** Python Flask + SQLite
**Data:** Fictional test records

## 1. Secret Key Management

**Historical state**
- A hardcoded fallback secret was present in a historical Git commit.
- The historical finding was verified using Git history.

**Current state**
- The application reads LAB_SECRET_KEY from the environment.
- The hardcoded fallback is absent from current app.py.
- The .env file is excluded from Git.

**Remaining limitation**
- The historical commit remains in repository history.
- Administrator password rotation has not been confirmed.

## 2. Borrower-Level Authorisation

**Initial review**
- The original schema did not define borrower ownership or user roles.
- The borrower detail and API routes required login but did not enforce record ownership.

**Verification**
- A local borrower_access mapping was added for testing.
- Borrower 1 was assigned to admin, not reviewer.
- The authenticated reviewer received HTTP 200 from both the detail route and API route.

**Result**
- Record-level authorisation failure demonstrated in the local lab.
- Ownership enforcement remains unimplemented.

Evidence: runtime/idor-verification.md and evidence-log.md E-11.

## 3. Search Query

- The application uses a parameterized SQL query.
- A harmless SQL-like input was treated as search data.
- SQL injection was not demonstrated.

Evidence: runtime/sql-injection-verification.md.

## 4. Session Cookie Configuration

**Observed Task 2 runtime settings**
- HttpOnly: False
- Secure: False
- SameSite: None

These settings are intentionally weak for the local assessment exercise.

**Remaining work**
- Session cookie hardening is not yet implemented.
- No session compromise was demonstrated.

Evidence: runtime/cookie-config-task2.txt and evidence-log.md E-10.

## 5. Monitoring

- A failed-login detection script is available.
- Synthetic test logs produced an alert at five failed attempts.
- This is a local demonstration, not production monitoring.

Evidence: monitoring/detection-test-report.md.

## 6. Overall Assessment

The historical secret fallback is absent from current application code.
Record-level authorisation failure was demonstrated in the local lab.
Weak session cookie settings were observed.
SQL injection was not demonstrated because the search query is parameterized.

Task 3 remediation and retesting remain separate work.
All tests used fictional records in the local environment.

## 7. Fixed-Version Authorization Retest

A separate hardened copy was created as `fixed_app.py`, using `fixed_database.db`. The original vulnerable application and its evidence were preserved.

| Check | Original application | Fixed application |
|---|---|---|
| Dashboard record filtering | All borrower records displayed | Assigned records only |
| Own borrower detail | 200 | 200 |
| Other user's borrower detail | 200 | 403 |
| Own borrower API | 200 | 200 |
| Other user's borrower API | 200 | 403 |
| HttpOnly cookie | False | True |
| SameSite cookie | None | Lax |
| Secure cookie | False | False for local HTTP testing |

Admin and reviewer authorization retests both passed. The fixed application returned 403 for cross-user detail and API requests.

Evidence: `fixed-authorization-test.md`.

Note: Secure=False is retained only for local HTTP testing. Production deployment must use HTTPS and Secure=True.

## 8. Dashboard and Cookie Retest

The fixed dashboard was independently checked for both accounts.

- Admin: 13 assigned records visible; zero cross-user records.
- Reviewer: 12 assigned records visible; zero cross-user records.
- Both dashboard responses returned HTTP 200.

Cookie configuration verification passed:
- HttpOnly=True
- SameSite=Lax
- Secure=False for local HTTP testing only.

Evidence: `fixed-dashboard-cookie-test.md`.
