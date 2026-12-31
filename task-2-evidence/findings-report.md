# Task 2 – Security Findings Report

**Project:** Microfinance Lending Security Lab  
**Author:** Afifa Qayyum  
**Client:** Ezitech  
**Environment:** Local Ubuntu WSL2  
**Application:** Flask + SQLite  
**Data:** Fictional generated borrower records  
**Assessment date:** 30 December 2026

## 1. Scope

Testing was limited to the locally hosted sample application.
Only fictional generated borrower records were used.
No external system or real customer data was tested.

## 2. Findings and Attacker-Gain Ranking

### F-01 – Broad Dashboard Data Exposure
**Related weakness:** W-01  
**Location:** app.py, lines 109–142

**Request:** GET /dashboard

**Observed response:** The authenticated dashboard displayed
25 fictional borrower records, including sample borrower information.

**Potential attacker gain:** A user with excessive dashboard
permissions could view borrower information beyond their duties.

**Limitation:** The test used an authenticated local account.
Unauthorized cross-user access was not demonstrated.

### F-02 – Borrower Detail Authorization Design Gap
**Related weakness:** W-02  
**Location:** app.py, lines 190–214

**Request:** GET /borrower/2

**Observed response:** HTTP 200. The application displayed
fictional borrower ID 2 for the authenticated local test account.
**Evidence reference:** E-08 in evidence-log.md.
**Potential attacker gain:** In a multi-user system, missing
record-level authorization could expose records outside a user's
responsibilities.

**Verification:** E-11 confirms reviewer received HTTP 200
for borrower 1, assigned to admin but not reviewer.
See task-2-evidence/runtime/idor-verification.md.

**Potential impact:** Access to borrower records outside assigned permissions.

### F-03 – Borrower API Authorization Design Gap
**Related weakness:** W-03  
**Location:** app.py, lines 217–242

**Request:** GET /api/borrowers/2

**Observed response:** HTTP 200. The API returned fictional
borrower information and repayment history.
**Evidence reference:** E-09 in evidence-log.md.
**Potential attacker gain:** Excessive API permissions could
allow access to borrower information beyond assigned duties.

**Verification:** E-11 confirms reviewer received HTTP 200
from the API for borrower 1, not assigned to reviewer.
See task-2-evidence/runtime/idor-verification.md.

**Potential impact:** Access to borrower information and repayment history outside assigned permissions.

### F-04 – Historical Hardcoded Secret
**Related weakness:** W-04  
**Historical commit:**
10f2f588d97c0c2a8a03b999bd819f6df5fed9e3

**Evidence:** The historical app.py was inspected using git show.
A hardcoded fallback secret was confirmed in the historical commit.

**Potential attacker gain:** Exposure of a deployed application's
secret could weaken session protection.

**Current status:** The fallback was removed from the current
application. The historical commit remains in Git history.

## 3. Session Cookie Configuration

**Related weakness:** W-05

Current Task 2 runtime settings:

- SESSION_COOKIE_HTTPONLY = False
- SESSION_COOKIE_SECURE = False
- SESSION_COOKIE_SAMESITE = None

**Evidence:** `runtime/cookie-config-task2.txt`

These settings were intentionally configured as weak for this
local assessment. A production deployment should enable
appropriate cookie protections, including HttpOnly, Secure
under HTTPS, and a suitable SameSite policy.

No session compromise or session hijacking was demonstrated.

## 4. Search Review

**Request:** GET /dashboard?search=Fatima

**Observed response:** Search results displayed fictional
borrower Fatima Iqbal, ID 2.

The reviewed SQL query uses parameterized SQL.
SQL injection was not demonstrated.

## 5. Evidence Limitations

- Only an authenticated local test account was used.
- No unauthorized borrower access was demonstrated.
- No SQL injection was demonstrated.
- No session compromise was demonstrated.
- A matching API server log entry was unavailable.
- The historical secret was verified through Git history.
- E-11 independently verifies the detail and API ownership failures
  using the local admin and reviewer accounts.
- W-02 and W-03 are confirmed in the local lab through E-11.
- SQL injection was not demonstrated or seeded.
- Session compromise was not demonstrated.

## 6. Conclusion

The assessment identified broad data exposure concerns,
record-level authorization design gaps, a historical hardcoded
secret, and session-cookie configuration improvements.

The report separates verified findings from unproven scenarios.
Record-level authorization failures were verified in the local lab.
SQL injection was not seeded or demonstrated.

## Record-Level Authorisation – Verification Addendum

Date: 31 December 2026

A local borrower_access ownership mapping was created for the test.
Borrower 1 was assigned to admin and not to reviewer.

The reviewer authenticated successfully (login response HTTP 302).
Despite not being assigned borrower 1, the reviewer received:

- GET /borrower/1 – HTTP 200 OK
- GET /api/borrowers/1 – HTTP 200 OK

The routes do not enforce the ownership mapping. This confirms a
record-level authorisation failure in the local fictional application.

Evidence: task-2-evidence/runtime/idor-verification.md
Evidence log: E-11

Scope: Local Ubuntu WSL2 and fictional sample records only.
