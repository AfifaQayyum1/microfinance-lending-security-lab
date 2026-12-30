# Failed Login Monitoring Plan

## Purpose
Monitor local application authentication logs for repeated failed login events.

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

## Recommendation
Review repeated failed login alerts, investigate suspicious activity through approved procedures, and protect authentication logs from unauthorised modification.
