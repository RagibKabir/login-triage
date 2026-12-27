"""Replay one synthetic sign-in case. Run with Python 3.9+."""
import csv
from datetime import datetime
from pathlib import Path


def replay(path):
    with path.open(encoding="utf-8", newline="") as source:
        events = list(csv.DictReader(source))
    if not events or len({(e["account"], e["source_ip"]) for e in events}) != 1:
        raise ValueError("Expected one account and source IP for this lab.")
    times = [datetime.strptime(e["lab_time"], "%H:%M:%S") for e in events]
    if times != sorted(times):
        raise ValueError("Expected chronological records from the same lab day.")
    previous = times[0]
    for event, time in zip(events, times):
        gap = int((time - previous).total_seconds())
        print(f"{event['lab_time']}  +{gap:2d}s  {event['event']}")
        previous = time
    failures = [t for t, e in zip(times, events) if e["event"] == "Login failed"]
    print(f"Failed logins: {len(failures)}")
    if failures:
        print(f"First to last failure: {(failures[-1] - failures[0]).seconds}s")
    print(f"Total elapsed: {(times[-1] - times[0]).seconds}s")


if __name__ == "__main__":
    replay(Path(__file__).with_name("authentication.csv"))
