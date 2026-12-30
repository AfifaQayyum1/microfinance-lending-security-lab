# Task 2 – Security Weaknesses Register

Project: Microfinance Lending Security Lab
Author: Afifa Qayyum
Environment: Local Ubuntu WSL2
Application: Flask + SQLite
Data: Fictional test records only

## W-01 – Excessive Dashboard Data Exposure

File: app.py
Lines: 101–105

Observation:
The dashboard retrieves all borrower records using SELECT *.
There is no borrower-level filtering in this query.

Potential Impact:
Authenticated users can view borrower information beyond
the records they may need.

## W-02 – Missing Borrower-Level Authorisation

File: app.py
Lines: 171–183

Observation:
The borrower detail route checks whether a borrower exists
but does not verify whether the logged-in user is authorised
to access that borrower.

Potential Impact:
A logged-in user may access records without a record-level
permission check.

## W-03 – Missing API Record-Level Authorisation

File: app.py
Lines: 197–202

Observation:
The API requires authentication but does not perform a
borrower ownership or permission check.

Potential Impact:
Authenticated users may retrieve borrower records without
record-level authorisation.

## W-04 – Hardcoded Fallback Secret Key

File: app.py
Lines: 10–12

Observation:
The application uses a hardcoded fallback secret key when
LAB_SECRET_KEY is not configured.

Potential Impact:
If deployed with the fallback value, session security
could be weakened.

## Testing Scope

All observations relate only to the locally hosted
fictional application and synthetic borrower records.
No external systems or real customer data were tested.

These are preliminary code-review findings. Their
reproducibility and actual impact must be documented
in the Task 2 evidence report.
