# Task 3 – SQL Injection Fix Verification

## Change Verified
The dashboard search query in `fixed_app.py` uses parameterized SQL.

```python
query += " AND borrowers.full_name LIKE ?"
params.append(f"%{search}%")
```
## Test Environment
- Flask test client
- Temporary database: /tmp/microfinance_test.db
- Original database was not modified.

## Test Results

| Test | Result |
|---|---|
| Normal borrower search | PASS |
| SQL injection-style input treated as literal text | PASS |
| Unauthorized extra rows returned | 0 |

## Conclusion
The dashboard search input is passed as a SQL parameter rather than being directly concatenated into the SQL statement. Both verification tests passed.

## Additional SQL Query Review

A read-only review of `fixed_app.py` confirmed parameterized values in:
- Login username lookup
- Borrower registration
- Dashboard search and count queries
- Borrower ownership checks
- Borrower detail and repayment queries
- Borrower API and repayment queries

No user-supplied value was found directly interpolated into these inspected SQL statements.

## Assessment Clarification

The original assessment did not demonstrate SQL injection. Therefore, this evidence records parameterized-query verification and regression testing, not a confirmed SQL injection vulnerability remediation.
