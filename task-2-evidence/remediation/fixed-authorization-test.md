# Fixed Application – Authorization Retest

**Project:** Microfinance Lending Security Lab
**Environment:** Local Ubuntu WSL2
**Application:** Separate hardened Flask application
**Database:** fixed_database.db
**Test date:** 31 December 2026

## Test Scope

The fixed application was tested using the existing fictional admin and reviewer accounts and their borrower ownership mappings.

The Flask test client was used with test sessions assigned to each user. No real customer data or external systems were involved.

## Results

| Test | Admin | Reviewer |
|---|---:|---:|
| Own borrower detail | 200 | 200 |
| Other user's borrower detail | 403 | 403 |
| Own borrower API | 200 | 200 |
| Other user's borrower API | 403 | 403 |
| Dashboard response | 200 | 200 |

## Outcome

- Admin authorization checks: PASS
- Reviewer authorization checks: PASS
- Overall authorization retest: PASS

The fixed detail and API routes check the current user's borrower assignment before returning borrower information. Requests for another user's assigned borrower return HTTP 403 Forbidden.

The dashboard query is restricted to borrower records assigned to the logged-in user.

## Limitations

This was a local application-level test using Flask's test client and pre-established test sessions. It did not constitute a production penetration test or a full browser-based authentication test.

Only fictional generated records were used.
