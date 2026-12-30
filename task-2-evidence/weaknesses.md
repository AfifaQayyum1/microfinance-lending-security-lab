# Task 2 – Security Weaknesses Register

Project: Microfinance Lending Security Lab
Author: Afifa Qayyum
Environment: Local Ubuntu WSL2
Application: Flask + SQLite
Data: Fictional test records only

## W-01 – Broad Dashboard Data Exposure

File: app.py
Lines: 99–132
SQL query: Lines 106–114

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
Lines: 180–204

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
Lines: 207–232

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
The application contains a hardcoded fallback secret key
used when LAB_SECRET_KEY is not configured.

Potential Impact:
If deployed using the fallback value, knowledge of that
value could weaken the protection of Flask sessions.

Evidence:
The historical hardcoded value was verified in Git history.

Limitation:
This finding documents the historical code. It does not
claim that a production system was accessed.

## W-05 – Session Cookie Hardening Not Configured

File: app.py
Reference: Runtime Flask configuration inspection

Observation:
SESSION_COOKIE_SECURE was False and
SESSION_COOKIE_SAMESITE was None in the local test
configuration. SESSION_COOKIE_HTTPONLY was True.

Potential Impact:
A production HTTPS deployment should use appropriate
cookie protections to reduce exposure of session cookies.

Limitation:
This is a configuration observation. It is not proof
of session hijacking or unauthorized session access.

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
- Successful authenticated requests do not independently
  prove unauthorized access.
- W-02 and W-03 are code-review observations, not verified
  unauthorized-access demonstrations.
- The borrower search uses parameterized SQL queries.
- SQL injection was not demonstrated.
- W-04 was verified through historical Git evidence.
- W-05 was identified through runtime configuration inspection.
- These findings should not be interpreted as proof that
  a real financial system is vulnerable.
