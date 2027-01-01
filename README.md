# Microfinance Lending Security Lab

**Intern:** Afifa Qayyum
**Client:** Ezitech
**Technology:** Cyber Security
**Application:** Python Flask and SQLite
**Environment:** Ubuntu WSL2 on a local computer

## Project Overview

An educational microfinance lending application used for a local security assessment. It includes borrower records, repayment history, authentication, a web interface and a JSON API.

## Sample Data Disclaimer

All borrower names, identity numbers, bank details, loan records and repayment histories are fictional generated data. No real customer or banking information is used.

## Authorisation and Scope

All testing is restricted to the author's own local Ubuntu WSL2 laboratory and the sample application. No external systems or third-party accounts are tested.

See `SCOPE.md` for the scope and authorisation statement.

## Technology Stack

- Python and Flask
- SQLite
- HTML and CSS
- Git and GitHub
- Ubuntu WSL2

## Run the Application

```bash
cd ~/projects/microfinance-lending-security-lab
source .venv/bin/activate
python app.py

```

## Project Versions

- `app.py`: Original assessment application.
- `fixed_app.py`: Separate fixed application with dashboard filtering and record ownership checks.

The original assessment application is preserved.

## Security Findings

The local assessment documented the following findings:

- Broad dashboard data exposure.
- Borrower detail record-level authorization gap.
- Borrower API record-level authorization gap.
- Historical hardcoded fallback secret, removed from current code.
- Weak session cookie configuration in the original assessment app.

The original search query uses parameterized SQL.
SQL injection was not demonstrated and is not reported
as a confirmed vulnerability.

Evidence is available in `task-2-evidence/`.
See `weaknesses.md`, `findings-report.md`, and `evidence-log.md`
for findings, verification details, and limitations.

## Remediation Results

- Own-record authorization: PASS.
- Cross-user detail and API access blocked: PASS.
- Admin dashboard: 13 assigned records visible.
- Reviewer dashboard: 12 assigned records visible.
- Cross-user dashboard records visible: 0.
- HttpOnly and SameSite cookie configuration: PASS.

See `task-2-evidence/remediation/` for verification reports.

## Monitoring

The Python detection script checks failed-login patterns against a synthetic sample log. Live production log integration is not claimed.

## Local Setup

Activate the virtual environment and install dependencies:

    source .venv/bin/activate
    pip install -r requirements.txt

Generate fictional sample data using `python generate_data.py`.

Configure the local LAB_SECRET_KEY environment variable before running `python app.py`.

The fixed application uses a separate local `fixed_database.db`. Database files are excluded from Git.

## Task 3 – Security Review

Task 3 review and local retest evidence are available in `task-3-evidence/`.

- Session cookie flags: HttpOnly, Secure and SameSite=Lax verified.
- Borrower ownership checks: dashboard, detail and API retests passed.
- Parameterized search query handling verified; SQL injection was not demonstrated in the original assessment.
- Local LAB_SECRET_KEY rotated and verified; `.env` excluded from Git.
- Historical secret remains in Git history; history rewriting has not been performed.
- Administrator password rotation is not confirmed.

See `task-3-evidence/security-review.md` for changes, retest results, accepted trade-off and limitations.

## Current Status

Task 3 local security review and documented retests are complete. Historical Git secret exposure and administrator password rotation remain limitations. Task 4 and the final demonstration remain pending.

## Task 3 – Security Fixes and Verification

### 1. Borrower Ownership and Access Control

The fixed application enforces borrower ownership at three points:

- Dashboard filtering: `fixed_app.py`, lines 116–160.
  The dashboard joins `borrowers` with `borrower_access` and filters
  records using the authenticated user's session ID.

- Borrower detail page: `fixed_app.py`, lines 216–244.
  The `borrower_detail()` route checks the authenticated user's
  ownership before returning borrower details or repayment records.

- Borrower API: `fixed_app.py`, lines 247–265.
  The `borrower_api()` route performs the same ownership check
  before returning borrower data.

Retest evidence: `task-3-evidence/authorization-tests.md`

Results:
- Dashboard assigned-record isolation: PASS
- Unauthorized borrower detail request: HTTP 403
- Unauthorized borrower API request: HTTP 403

All authorization tests used synthetic records in a temporary
local database.

### 2. Application Secret Removal and Rotation

The hardcoded application secret was removed from `app.py`.
The application now loads `LAB_SECRET_KEY` from local configuration
and refuses to start if it is missing.

The local `LAB_SECRET_KEY` was rotated. Its value was verified
without displaying it. The `.env` file is excluded from Git
and has restricted local permissions.

Git history was rewritten using `git-filter-repo` to remove the
historical hardcoded secret from reachable repository history.
All 46 reachable commits were scanned after rewriting, with
zero matches for the old secret. The rewritten history was
force-pushed to GitHub.

Old clones, public forks, and external copies may still contain
previous repository history.

Further evidence: `task-3-evidence/secret-management-test.md`

### 3. Security Review and Retest Mapping

The security review, accepted trade-off, fix commit mapping,
and verification results are documented in:

`task-3-evidence/security-review.md`

Detailed test evidence:
- `task-3-evidence/session-security-test.md`
- `task-3-evidence/authorization-tests.md`
- `task-3-evidence/sql-injection-test.md`
- `task-3-evidence/secret-management-test.md`

SQL parameterization was verified in the inspected code.
SQL injection was not demonstrated in the original assessment.
