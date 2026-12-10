#!/usr/bin/env python3
"""Neuroplasticity Daily Tracker - Log conscious development"""

from datetime import datetime
import json
from pathlib import Path

TODAY = datetime.now().strftime("%Y-%m-%d")
TRACKING_FILE = Path("/root/secondbrain/neuroplasticity_tracker.json")

def get_tracker():
    if TRACKING_FILE.exists():
        with open(TRACKING_FILE, 'r') as f:
            return json.load(f)
    return {"days": []}

def log_day(practice, intention, outcome):
    data = get_tracker()
    entry = {
        "date": TODAY,
        "practice": practice,  # meditation, mindfulness, gratitude
        "intention": intention,
        "outcome": outcome,
        "timestamp": datetime.now().isoformat()
    }
    data["days"].append(entry)
    
    with open(TRACKING_FILE, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"✅ Logged neuroplasticity practice for {TODAY}")
    print(f"   Practice: {practice}")
    print(f"   Intention: {intention}")

def get_progress():
    data = get_tracker()
    days_count = len(data.get("days", []))
    print(f"Neuroplasticity Practice Streak: {days_count} days")
    return days_count

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 4:
        log_day(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        print("Usage: python neuroplasticity_tracker.py <practice> <intention> <outcome>")
        get_progress()