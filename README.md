# Microfinance Lending Security Lab

**Intern:** Afifa Qayyum  
**Client:** Ezitech  
**Technology:** Cyber Security  
**Development:** Python Flask and SQLite

## Project Overview

A sample microfinance lending application developed
for educational cybersecurity assessment.

## Features

- Borrower registration and login
- Borrower listing
- Loan records
- Generated identity and bank details
- Repayment history
- JSON API

## Technology Stack

- Python
- Flask
- SQLite
- HTML and CSS
- Git and GitHub
- Ubuntu WSL2

## Sample Data Disclaimer

All borrower identities, identity numbers, bank details,
loan records and repayment histories are fictional
generated sample data.

No real customer information or banking data is used.

## Authorisation and Scope

All development and testing are restricted to my own
laptop, Ubuntu WSL2 laboratory and locally running
sample application.

NO OTHER SYSTEM WILL BE TOUCHED.

See SCOPE.md for the complete authorisation statement.

## How to Run the Application

1. Open project directory:
   cd ~/projects/microfinance-lending-security-lab

2. Activate environment:
   source .venv/bin/activate

3. Generate sample data:
   python generate_data.py

4. Start application:
   python app.py

5. Open browser:
   http://127.0.0.1:5000

## Demo Login

Demo credentials are provided separately for authorised local lab testing.
Do not publish passwords or secrets in this repository.

## Application Pages

- Login
- Borrower Dashboard
- Borrower Registration
- Borrower Details
- Repayment History
- JSON API

## Project Status

Task 1: Local sample application development and initial testing completed.

Task 2: Security assessment documentation and initial evidence collection completed. Further validation and remaining deliverables are pending.

Completed activities:
- Created a Python script to detect repeated failed login events.
- Tested the monitoring script using fictional sample authentication logs.
- Added a failed login monitoring plan and security remediation report.
- Reviewed dashboard data exposure.
- Reviewed borrower detail and JSON API authorisation.
- Identified a hardcoded fallback secret in Git history.
- Reviewed session cookie security configuration.
- Added and tested borrower name search.
- Documented security findings, evidence and testing limitations.

Security Note:
Borrower search uses parameterized SQL queries.
SQL injection was not demonstrated.
Record-level authorisation gaps were identified through code review; unauthorised access was not independently tested.

All testing uses fictional data in a local environment.

## Dashboard UI Improvement (30 December 2026)

Improved the borrower dashboard layout and styling. Added responsive summary cards for total borrowers and active loans, improved table presentation, and adjusted navigation button styling. Tested the updated dashboard locally using fictional borrower records.

## Task 2 – Security Assessment Evidence

- `task-2-evidence/remediation/before-after-comparison.md` – Before/after security comparison.
- `task-2-evidence/monitoring/detection-test-report.md` – Failed-login detection test evidence.

The following defensive review documents are available:

- `task-2-evidence/weaknesses.md` – Security weaknesses register and preliminary risk ranking.
- `task-2-evidence/evidence-log.md` – Local assessment evidence log.
- `task-2-evidence/findings-report.md` – Findings report with collected evidence, attacker-gain ranking and verification limitations.
- `task-2-evidence/remediation/remediation-report.md` – Security configuration changes and review.
- `task-2-evidence/runtime/authorization-schema-review.md` – User roles and borrower ownership schema review.
- `task-2-evidence/runtime/cookie-config-after.txt` – Runtime cookie configuration evidence.
- `task-2-evidence/monitoring/` – Failed-login detection script, sample logs and monitoring plan.

### Assessment Limitations

This assessment includes code and configuration review of the local sample application.

Four deliberately seeded weaknesses have not been independently verified.
No SQL injection, unauthorized borrower access or session compromise was demonstrated.

The historical hardcoded secret was identified in Git history and removed from the current application code. The historical commit remains in repository history.

All assessment activities were restricted to the local lab and fictional sample data.
