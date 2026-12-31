# Security Remediation Report

**Project:** Microfinance Lending Security Lab  
**Author:** Afifa Qayyum  
**Environment:** Local Ubuntu WSL2  
**Application:** Python Flask and SQLite  
**Date:** 30 December 2026

## 1. Executive Summary

This report documents recommended security improvements for the educational Microfinance Lending application.

The review was limited to a locally hosted application using fictional borrower records. Findings include code-review observations, a historical hardcoded secret, and session-cookie configuration observations.

## 2. Findings and Recommended Remediation

### W-01 – Dashboard Data Exposure

**Observation:** The dashboard displays borrower records to the authenticated test account.

**Recommendation:**
- Apply role-based access control.
- Restrict borrower records according to the user's authorised responsibilities.
- Display only the information required for each role.

**Verification:** The original dashboard displayed 25 fictional
borrower records to the authenticated test account.
The fixed dashboard tests confirmed that admin sees 13 assigned
records and reviewer sees 12 assigned records, with zero
cross-user records visible.
Evidence: evidence-log.md and remediation/fixed-dashboard-cookie-test.md.

### W-02 – Borrower Detail Authorisation

**Observation:** The borrower detail route checks authentication and record existence. A separate borrower-level permission check was not identified during code review.

**Recommendation:**
- Implement server-side record-level authorisation.
- Verify that users can access only records permitted by their assigned role.
- Return an appropriate access-denied response when permission is absent.

**Verification:** E-11 confirmed that the reviewer received
HTTP 200 for a borrower assigned to admin, not reviewer.
The fixed application authorization retest returned HTTP 403
for another user's borrower record.
Evidence: runtime/idor-verification.md and
remediation/fixed-authorization-test.md.

### W-03 – Borrower API Authorisation

**Observation:** The API route requires authentication but does not contain a separate borrower-level permission check.

**Recommendation:**
- Apply the same authorisation policy to API routes as web pages.
- Return only the minimum necessary borrower information.
- Review API responses for unnecessary sensitive fields.

**Verification:** E-11 confirmed the same authorization gap
in the original borrower API. The fixed application returned
HTTP 403 for another user's borrower API request.
Evidence: runtime/idor-verification.md and
remediation/fixed-authorization-test.md.

### W-04 – Hardcoded Fallback Secret

**Observation:** A hardcoded fallback Flask secret was found in historical Git history.

**Recommendation:**
- Load the secret from a protected environment variable.
- Remove insecure fallback values.
- Rotate any secret that may have been exposed.
- Avoid committing `.env` files or credentials.

**Implementation:** The hardcoded fallback was removed from the current `app.py`. Flask now loads `LAB_SECRET_KEY` from the environment using `python-dotenv`. A local `.env` file was created and confirmed ignored by Git.

**Verification:** Application import confirmed that a secret key is loaded. Python syntax check passed. The actual secret value was not displayed. The historical Git commit still contains the earlier fallback; this change does not erase Git history. The existing admin password was not rotated.

### W-05 – Session Cookie Configuration

**Original observation:**
The original assessment application used:
- SESSION_COOKIE_HTTPONLY=False
- SESSION_COOKIE_SECURE=False
- SESSION_COOKIE_SAMESITE=None

**Remediation implemented in fixed_app.py:**
- SESSION_COOKIE_HTTPONLY=True
- SESSION_COOKIE_SECURE=False
- SESSION_COOKIE_SAMESITE=Lax

**Verification:**
The fixed dashboard and cookie test passed.
HttpOnly and SameSite protections were verified.
Secure remains False because the application uses local HTTP.

Secure must be enabled for HTTPS production deployment.

No session compromise or hijacking was demonstrated.

## 3. Fixed Application Authorization Retest

The separate fixed application was tested using fictional
admin and reviewer accounts.

- Own borrower detail: HTTP 200.
- Other user's borrower detail: HTTP 403.
- Own borrower API: HTTP 200.
- Other user's borrower API: HTTP 403.
- Dashboard access: HTTP 200.
- Cross-user dashboard records: 0.

**Overall result:** PASS.

Evidence:
- remediation/fixed-authorization-test.md
- remediation/fixed-dashboard-cookie-test.md

These results apply to the separate fixed application,
not the original assessment application.

## 4. SQL Search Review

The borrower search uses parameterized SQL queries.

**Recommendation:** Continue using parameterized queries for all database operations. Avoid constructing SQL statements by concatenating user input.

**Verification:** SQL injection was not demonstrated.

## 5. Monitoring Recommendations

- Monitor repeated failed login attempts.
- Review unusual authentication activity.
- Record access-denied events.
- Monitor changes to user roles and permissions.
- Review application errors and unexpected API activity.
- Protect logs from unauthorised modification.

## 6. Current Limitations

- The application uses fictional sample data.
- Testing was restricted to the local Ubuntu WSL2 environment.
- Some findings are code-review observations rather than independently verified vulnerabilities.
- The hardcoded fallback secret remediation has been implemented and configuration loading verified.
- HttpOnly and SameSite protections passed in the fixed application.
- Secure cookies must be enabled for HTTPS production deployment.
- The original application retains its weak cookie configuration.
- Borrower-level authorization was implemented in fixed_app.py
  and verified using local Flask test-client tests.
- The original app.py retains the documented authorization gaps.
- SQL injection was not demonstrated.
- No production penetration test was performed.
- No complete measured before/after security comparison is available yet.

## 7. Conclusion

The review identified areas where access control, secret management, session configuration, and monitoring should be strengthened.

Recommended fixes should be implemented and verified before the application is considered ready for deployment.

No production banking system or real customer information was involved.
