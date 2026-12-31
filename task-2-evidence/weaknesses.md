# Task 2 – Security Weaknesses Register

Project: Microfinance Lending Security Lab
Author: Afifa Qayyum
Environment: Local Ubuntu WSL2
Application: Flask + SQLite
Data: Fictional test records only

## W-01 – Broad Dashboard Data Exposure

File: app.py
Lines: 109–142
SQL query: Lines 117–124

Observation:
The dashboard query retrieves borrower records without
borrower-level filtering when no search term is provided.
The dashboard is protected by login_required.

Potential Impact:
If the application is intended to restrict users to
specific borrower records, displaying all records could
expose information beyond their assigned responsibilities.

Limitation:
The current lab uses a single administrative account.
No separate borrower-level access policy has been implemented
or tested. This is a code-review observation.

## W-02 – Borrower Detail Record-Level Authorisation

File: app.py
Lines: 190–214

Observation:
The borrower detail route checks authentication and whether
the requested borrower exists. It does not contain a
separate borrower-level permission check.

Potential Impact:
In a multi-user deployment with record-specific access
requirements, this could allow access beyond a user's
assigned records.

Limitation:
The current lab does not implement borrower ownership
or separate user permissions. Unauthorized access has
not been independently tested.

## W-03 – API Record-Level Authorisation

File: app.py
Lines: 217–242

Observation:
The borrower API requires login and checks whether the
borrower exists. No separate borrower-level permission
check is present in this route.

Potential Impact:
In a multi-user deployment with record-specific access
requirements, borrower information could be exposed
beyond a user's assigned permissions.

Limitation:
The current lab uses a single administrative account.
Unauthorized API access has not been independently tested.

## W-04 – Hardcoded Fallback Secret Key

File: app.py
Historical lines: 11–14

Observation:
A hardcoded fallback secret key existed in historical
app.py code. It was identified in Git commit
10f2f588d97c0c2a8a03b999bd819f6df5fed9e3.

Current status:
The fallback has been removed from current app.py.
LAB_SECRET_KEY is now loaded from the local environment
using python-dotenv. The local .env file is Git-ignored.
The historical commit remains in Git history.

Potential Impact:
If deployed using the fallback value, knowledge of that
value could weaken the protection of Flask sessions.

Evidence:
The historical hardcoded value was verified in Git history.

Limitation:
This finding documents historical code, not a current
hardcoded fallback. The existing admin password was not
rotated as part of this change. No production system was accessed.

## W-05 – Weak Session Cookie Configuration

File: app.py
Reference: Intentional Task 2 lab configuration
Evidence: runtime/cookie-config-task2.txt

Observation:
The current local Flask configuration has:
- SESSION_COOKIE_HTTPONLY = False
- SESSION_COOKIE_SECURE = False
- SESSION_COOKIE_SAMESITE = None

These settings were intentionally configured as weak
for the local Task 2 security assessment.

Potential Impact:
In an unsuitable deployment, missing cookie protections
could increase exposure of session cookies to client-side
scripts or insecure transport.

Limitation:
This is a configuration finding. No session theft,
hijacking or unauthorised session access was demonstrated.

## Preliminary Risk Ranking

The following ranking is based on potential impact if the
application were deployed with the relevant access model.
It is not a ranking of confirmed exploitation.

1. W-01 – Broad dashboard data exposure.
2. W-02 – Borrower detail record-level authorisation gap.
3. W-03 – API record-level authorisation gap.
4. W-04 – Hardcoded fallback secret key.
5. W-05 – Session cookie hardening.

## Testing Scope and Limitations

- Testing was limited to the locally hosted lab application.
- All borrower records are fictional and synthetic.
- No external systems or real customer data were tested.
- E-01 to E-10 include authenticated observations and configuration
  checks; E-11 separately verifies unauthorized record access.
- W-02 and W-03 were verified through the local ownership-mapping test
  documented in E-11.
- The borrower search uses parameterized SQL queries.
- SQL injection was not demonstrated.
- W-04 was verified through historical Git evidence.
- W-05 was identified through runtime configuration inspection.
- These findings should not be interpreted as proof that
  a real financial system is vulnerable.

## W-02/W-03 – Verification Addendum (31 December 2026)

The earlier code-review-only limitation has been updated following a
local ownership-mapping test.

A borrower_access mapping assigned borrower 1 to admin and not reviewer.
The authenticated reviewer nevertheless received:

- GET /borrower/1 – HTTP 200 OK
- GET /api/borrowers/1 – HTTP 200 OK

The detail and API routes do not enforce the ownership mapping.
This demonstrates a record-level authorisation failure in this
fictional local lab.

See runtime/idor-verification.md and evidence-log.md E-11.
This does not establish access to real customer records or external systems.

## W-06 – Borrower Search SQL Injection (Not Demonstrated)

File: app.py
Route: GET /dashboard
Parameter: search
Reference: Lines 124–128
Evidence: runtime/sql-injection-verification.md

Observation:
The current search query uses a parameterized LIKE ?
placeholder and passes the search value separately to
conn.execute.

Test result:
A single quote was entered in the dashboard search field.
The page returned normally, with no visible SQL error.

Current status:
SQL injection was not demonstrated. The current query
remains parameterized. This entry is pending further
verification and is not a confirmed vulnerability.

No SQL injection or data exposure is claimed.
## W-05 – Weak Session Cookie Configuration

File: app.py
Reference: Lines 24–26
Evidence: runtime/cookie-config-task2.txt

Observed configuration:
- SESSION_COOKIE_HTTPONLY = False
- SESSION_COOKIE_SECURE = False
- SESSION_COOKIE_SAMESITE = None

Security impact:
These settings do not provide the recommended
browser-side protections for session cookies.

Verification:
The configuration was confirmed in the original
local Flask application.

Limitation:
No session theft or session hijacking was performed
or demonstrated.
