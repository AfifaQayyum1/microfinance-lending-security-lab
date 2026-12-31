# Failed Login Detection Test Report

**Project:** Microfinance Lending Security Lab
**Environment:** Local Ubuntu WSL2
**Log source:** sample-auth.log
**Data:** Synthetic demonstration events

## Test Command

python3 task-2-evidence/monitoring/detect_failed_logins.py task-2-evidence/monitoring/sample-auth.log

## Observed Output

- demo-user-01: 5 failed attempts.
- Alert generated for repeated failed login activity.
- demo-user-02: 1 failed attempt.
- Total failed login events: 6.

## Result

The monitoring script successfully detected repeated failed login activity for demo-user-01 at the configured threshold.

## Scope and Limitations

- The test used fictional sample authentication events.
- No real account or external system was accessed.
- This demonstrates script functionality, not a real-world attack.
