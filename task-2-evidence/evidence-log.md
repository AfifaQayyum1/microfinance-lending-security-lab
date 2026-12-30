
# Task 2 – Security Testing Evidence Log

Project: Microfinance Lending Security Lab
Author: Afifa Qayyum
Environment: Local Ubuntu WSL2
Application: Flask + SQLite
Data: Fictional test records only

## E-01 – Test User Login

Status: Completed

Observation:
- Login page opened successfully.
- Test account login succeeded.
- Dashboard became accessible after login.

## E-02 – Dashboard Data Exposure

Status: Completed

Observation:
- Dashboard displayed 25 borrower records.
- Dashboard displayed borrower information including names, identity numbers, bank details, loan amounts and status.
- The application currently displays all borrower records to the logged-in test account.

## E-03 – Borrower Detail Page

Status: Completed

Request:
GET /borrower/2

Observed response:
- HTTP 200
- Borrower ID: 2
- Name: Fatima Iqbal
- Loan status: Active
- Fictional test data was displayed.

## E-04 – Borrower JSON API

Status: Completed

Request:
GET /api/borrowers/2

Observed response:
- HTTP 200
- JSON response returned borrower information.
- Response included borrower ID, name, bank details, loan amount, loan status and repayment history.

Observed server log:
GET /api/borrowers/2?utm_source=chatgpt.com HTTP/1.1 200

## Evidence Limitations

- These tests were performed using the local test account.
- Successful access while logged in does not independently prove IDOR.
- Unauthorised borrower access has not yet been verified.
- Screenshots have not yet been added.
- Search injection and Git history evidence are pending.

## Scope

All testing was performed against the locally hosted lab application using fictional sample records. No external system was tested.
