# Application Security Monitoring Plan

## Purpose
Monitor the local lab authentication log for repeated failed login events. This implementation currently detects failed logins only.

## Detection Rule
- Event: FAILED_LOGIN
- Tracking field: source
- Threshold: 5 failed attempts
- Alert: Repeated failed login activity detected.

## Monitoring Script
`detect_failed_logins.py`

## Test Evidence
The script was tested using fictional sample authentication events.

- demo-user-01: 5 failed attempts — alert generated.
- demo-user-02: 1 failed attempt — no alert.
- Total events: 6.

## Limitations
- The sample log contains fictional events.
- This test does not prove detection on a production system.
- Real deployment would require approved log collection, access controls, and alert review.

## Additional Monitoring Recommendations

The current script does not detect the following events:
- Repeated requests for borrower records outside assigned ownership.
- Unusual borrower API access patterns.
- Unexpected application errors or input-validation failures.

These require suitable application audit events and separate detection rules before they can be claimed as implemented.

## Recommendation
Review repeated failed login alerts, investigate suspicious activity through approved procedures, and protect authentication logs from unauthorised modification.
