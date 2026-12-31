
# Task 2 – Security Testing Evidence Log

Project: Microfinance Lending Security Lab
Author: Afifa Qayyum
Environment: Local Ubuntu WSL2
Application: Flask + SQLite
Data: Fictional test records only

## E-01 – Test User Login

Status: Completed

Observation:
- Login page opened successfully.
- Test account login succeeded.
- Dashboard became accessible after login.

## E-02 – Dashboard Data Exposure

Status: Completed

Observation:
- Dashboard displayed 25 borrower records.
- Dashboard displayed borrower information including names, identity numbers, bank details, loan amounts and status.
- The application currently displays all borrower records to the logged-in test account.

## E-03 – Borrower Detail Page

Status: Completed

Request:
GET /borrower/2

Observed response:
- HTTP 200
- Borrower ID: 2
- Name: Fatima Iqbal
- Loan status: Active
- Fictional test data was displayed.

## E-04 – Borrower JSON API

Status: Completed

Request:
GET /api/borrowers/2

Observed response:
- HTTP 200
- JSON response returned borrower information.
- Response included borrower ID, name, bank details, loan amount, loan status and repayment history.

Evidence source:
Authenticated API response observed during local testing.

Log verification:
No matching saved server log entry was available.

## Evidence Limitations

- Testing was performed using the local test account and fictional records.
- Successful authenticated access does not independently prove IDOR.
- Missing record-level authorization was identified through code review; unauthorized access was not independently tested.
- Screenshots were not collected; requests, responses and code review notes are documented in this log.
- Git history evidence for the hardcoded fallback secret is verified in E-05.
- Borrower search functionality is verified in E-06.
- Search uses parameterized SQL; SQL injection was not demonstrated or seeded.

## Scope

All testing was performed against the locally hosted lab application using fictional sample records. No external system was tested.
## E-05 – Hardcoded Secret in Git History

Status: Verified

File: app.py
Lines: 12–14

Finding:
A hardcoded fallback Flask secret key was present in the initial application commit.

Historical value:
[REDACTED – hardcoded lab secret]

The historical value is intentionally not reproduced in this report.

Commit:
10f2f588d97c0c2a8a03b999bd819f6df5fed9e3

Author: Afifa Qayyum
Commit date: 29 December 2026

Verification:
The historical source was inspected using git show.
The secret value was confirmed in the initial commit.

## E-06 – Borrower Search Functionality Test

Status: Passed

Endpoint:
GET /dashboard?search=Fatima

Test:
Searched for a fictional borrower using the dashboard search form.

Expected Result:
Only matching borrower records should be displayed.

Observed Result:
Fatima Iqbal was displayed with borrower ID 2.
Dashboard summary showed 25 total borrowers
and 8 active loans.

SQL Safety:
The search query uses parameterized SQL.
No SQL injection vulnerability was demonstrated.

Environment:
Local Flask application with fictional test data.

## E-07 – Dashboard HTTP Response Log

Date: 31 December 2026
Environment: Local Flask application

Request:
GET /dashboard HTTP/1.1

Observed server log:
127.0.0.1 - - [31/Dec/2026 12:07:42] "GET /dashboard HTTP/1.1" 200 -

Result:
The authenticated dashboard request returned HTTP 200.

Limitation:
This confirms successful authenticated dashboard access.
It does not independently establish unauthorized access.

## E-08 – Borrower Detail HTTP Response Log

Date: 31 December 2026
Environment: Local Flask application

Request:
GET /borrower/2 HTTP/1.1

Observed server log:
127.0.0.1 - - [31/Dec/2026 12:11:41] "GET /borrower/2 HTTP/1.1" 200 -

Result:
The authenticated local test account received HTTP 200.

Limitation:
This confirms normal authenticated access only.
It does not prove unauthorized borrower access or IDOR.

## E-09 – Borrower API HTTP Response Log

Date: 31 December 2026
Environment: Local Flask application

Request:
GET /api/borrowers/2 HTTP/1.1

Observed server log:
127.0.0.1 - - [31/Dec/2026 12:18:38] "GET /api/borrowers/2 HTTP/1.1" 200 -

Result:
The authenticated local test account received HTTP 200 from the borrower API.

Limitation:
This confirms normal authenticated API access only.
It does not prove unauthorized API access or IDOR.


## E-10 – Current Task 2 Session Cookie Configuration

**Date:** 31 December 2026
**Environment:** Local Ubuntu WSL2
**Application:** Flask local lab

**Configuration inspection:**
- SESSION_COOKIE_HTTPONLY = False
- SESSION_COOKIE_SECURE = False
- SESSION_COOKIE_SAMESITE = None

**Evidence file:** `runtime/cookie-config-task2.txt`

**Result:** The three session cookie settings were confirmed
through the Flask application's runtime configuration.

**Limitation:** This confirms weak configuration only. It does
not demonstrate session theft, hijacking or unauthorised access.

## E-11 – Record-Level Authorisation Verification

Date: 31 December 2026
Environment: Local Ubuntu WSL2
Test account: reviewer
Ownership check: Borrower 1 assigned to admin, not reviewer.

Requests and observed responses:
- GET /borrower/1 – HTTP 200 OK
- GET /api/borrowers/1 – HTTP 200 OK

Reviewer login returned HTTP 302, indicating the login flow redirected
after authentication.

Assessment:
Both routes returned HTTP 200 for a borrower not assigned to the
reviewer in the local borrower_access mapping. The routes do not
enforce this ownership mapping.

Evidence file:
runtime/idor-verification.md

Scope limitation:
Fictional data and local application only. No external system was tested.
