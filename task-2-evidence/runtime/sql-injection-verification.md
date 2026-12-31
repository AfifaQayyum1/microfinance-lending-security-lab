# W-06 – Borrower Search SQL Injection Verification

Application: Original Flask application
File: app.py
Route: GET /dashboard
Parameter: search

## Code Review
The search query currently uses a parameterized LIKE ? placeholder.
The search value is passed separately to conn.execute.

## Browser Test
A single quote was entered in the dashboard search field.
The dashboard returned normally with no visible SQL error.

## Backup
The original application backup is preserved at:
task-2-evidence/backups/app-before-sqli-seed.py

## Fixed Application
fixed_app.py remains unchanged and uses parameterized SQL.

## Result
W-06 has not been demonstrated as an active SQL injection vulnerability.
No SQL injection or data exposure is claimed.
