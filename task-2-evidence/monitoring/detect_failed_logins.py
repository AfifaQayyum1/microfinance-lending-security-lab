#!/usr/bin/env python3
"""Detect repeated failed login events in a local log file."""

import re
import sys
from collections import Counter
from pathlib import Path

THRESHOLD = 5

def analyse_log(log_path):
    path = Path(log_path)

    if not path.is_file():
        print(f"Error: Log file not found: {path}")
        return 1

    failed_attempts = Counter()

    pattern = re.compile(
        r"FAILED_LOGIN\s+source=(\S+)"
    )

    with path.open("r", encoding="utf-8") as log_file:
        for line in log_file:
            match = pattern.search(line)

            if match:
                failed_attempts[match.group(1)] += 1

    print("Failed Login Monitoring Report")
    print("--------------------------------")

    if not failed_attempts:
        print("No failed login events found.")
        return 0

    for source, count in sorted(failed_attempts.items()):
        print(f"Source: {source} | Failed attempts: {count}")

        if count >= THRESHOLD:
            print("ALERT: Repeated failed login activity detected.")

    print("--------------------------------")
    print(f"Total failed login events: {sum(failed_attempts.values())}")

    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 detect_failed_logins.py LOG_FILE")
        sys.exit(1)

    sys.exit(analyse_log(sys.argv[1]))
