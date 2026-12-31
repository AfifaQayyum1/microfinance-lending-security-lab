# Before and After Security Comparison

**Project:** Microfinance Lending Security Lab  
**Environment:** Local Ubuntu WSL2  
**Application:** Python Flask + SQLite  
**Data:** Fictional test records

## 1. Secret Key Management

**Before**
- The historical Git commit contained a hardcoded fallback secret key.
- This was verified in the repository's Git history.

**After**
- The application loads `SECRET_KEY` from the `LAB_SECRET_KEY` environment variable.
- The hardcoded fallback was removed from the current application code.
- `.env` is excluded through `.gitignore`.
- Python compilation and application import checks passed.

**Remaining work**
- The historical secret remains in Git history.
- The administrator password rotation has not been confirmed.

## 2. Borrower-Level Authorization

**Before**
- The users table has no role field.
- The borrowers table has no owner or user ID field.
- Reviewed borrower routes require authentication but have no separate borrower-level authorization check.

**After**
- No authorization redesign has been implemented or independently verified.
- Role-based access and borrower ownership remain recommended improvements.

**Status:** Code-review observation; unauthorized access has not been demonstrated.

## 3. Search Query

**Observed**
- The borrower search uses parameterized SQL.
- SQL injection was not demonstrated during this assessment.

**Status:** No confirmed SQL injection finding.

## 4. Session Cookie Configuration

**Observed runtime configuration**
- HttpOnly: True
- Secure: False
- SameSite: None

**Recommended improvement**
- Review Secure and SameSite settings before HTTPS production deployment.
- Review session expiry and logout behavior.

**Status:** Configuration observation; session compromise was not demonstrated.

## 5. Overall Assessment

The historical hardcoded secret fallback was removed from the current code and environment-based configuration is in place.

Borrower-level authorization design gaps and cookie configuration concerns remain open for further remediation and validation.

This comparison does not claim that four vulnerabilities were successfully exploited or independently verified. All work was limited to the local lab and fictional records.
