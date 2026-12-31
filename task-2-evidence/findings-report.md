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

**Limitation:** The database has no borrower ownership field
or defined record-level permission policy. IDOR is not confirmed.

### F-03 – Borrower API Authorization Design Gap
**Related weakness:** W-03  
**Location:** app.py, lines 217–242

**Request:** GET /api/borrowers/2

**Observed response:** HTTP 200. The API returned fictional
borrower information and repayment history.
**Evidence reference:** E-09 in evidence-log.md.
**Potential attacker gain:** Excessive API permissions could
allow access to borrower information beyond assigned duties.

**Limitation:** Unauthorized API access was not demonstrated.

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

Recorded runtime settings:

- SESSION_COOKIE_HTTPONLY = True
- SESSION_COOKIE_SECURE = False
- SESSION_COOKIE_SAMESITE = None

These settings require production review. Secure cookie settings
should be selected according to the HTTPS deployment environment.

No session compromise was demonstrated.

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
- W-02 and W-03 are code-review observations, not confirmed IDOR.
- Four deliberately seeded and independently verified weaknesses
  have not yet been established by the available evidence.

## 6. Conclusion

The assessment identified broad data exposure concerns,
record-level authorization design gaps, a historical hardcoded
secret, and session-cookie configuration improvements.

The report separates verified evidence from observations
and unverified attack scenarios. Further controlled validation
is required before claiming all four intended weaknesses
have been seeded and proven.
