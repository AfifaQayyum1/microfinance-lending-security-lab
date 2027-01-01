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
