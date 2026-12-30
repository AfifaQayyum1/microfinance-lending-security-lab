# Task 2 – Security Weaknesses Register

Project: Microfinance Lending Security Lab
Author: Afifa Qayyum
Environment: Local Ubuntu WSL2
Application: Flask + SQLite
Data: Fictional test records only

## W-01 – Excessive Dashboard Data Exposure

File: app.py
Lines: 101–114

Observation:
The dashboard retrieves all borrower records using SELECT *.
There is no borrower-level filtering in this query.

Potential Impact:
Authenticated users can view borrower information beyond
the records they may need.

## W-02 – Missing Borrower-Level Authorisation

File: app.py
Lines: 180-191

Observation:
The borrower detail route checks whether a borrower exists
but does not verify whether the logged-in user is authorised
to access that borrower.

Potential Impact:
A logged-in user may access records without a record-level
permission check.

## W-03 – Missing API Record-Level Authorisation

File: app.py
Lines: 207-218

Observation:
The API requires authentication but does not perform a
borrower ownership or permission check.

Potential Impact:
Authenticated users may retrieve borrower records without
record-level authorisation.

## W-04 – Hardcoded Fallback Secret Key

File: app.py
Lines: 11-14

Observation:
The application uses a hardcoded fallback secret key when
LAB_SECRET_KEY is not configured.

Potential Impact:
If deployed with the fallback value, session security
could be weakened.

## Testing Scope

All observations relate only to the locally hosted
fictional application and synthetic borrower records.
No external systems or real customer data were tested.

These are preliminary code-review findings. Their
reproducibility and actual impact must be documented
in the Task 2 evidence report.

## W-05 – Session Cookie Hardening Not Configured

File: app.py
Lines: Runtime configuration inspection; no explicit cookie settings in app.py

Observation:
The Flask session cookie configuration has
SESSION_COOKIE_SECURE set to False and
SESSION_COOKIE_SAMESITE set to None.

HTTPONLY is enabled, which is a positive security
setting. However, the Secure and SameSite settings
are not explicitly hardened.

Potential Impact:
In a production HTTPS deployment, cookies may lack
the intended transport and cross-site protections.
This is a configuration weakness, not proof of
session hijacking.

Evidence:
Verified using Flask application configuration
inspection in the local test environment.
