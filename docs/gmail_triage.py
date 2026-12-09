#!/usr/bin/env python3
"""
Gmail Triage Script — Auto-classifies and highlights priority emails.
Checks INBOX for:
1. Train ticket confirmations
2. Job applications (Google, Microsoft, etc.)
3. Interview invites
4. Critical deadlines

Usage:
  python gmail_triage.py [--check]
"""

import os
import re
from datetime import datetime
from pathlib import Path

EMAIL_FILE = Path("/root/secondbrain/docs/email_triage.txt")

# Priority email patterns
PATTERNS = {
    "ticket": [
        r"train.*ticket.*confirm",
        r"reservation.*confirm",
        r"pnr.*confirm",
        r"booking.*reference"
    ],
    "job": [
        r"google.*application",
        r"microsoft.*application",
        r"interview.*invite",
        r"offer.*extend",
        r"shortlisted",
        r"assessment.*schedule"
    ],
    "urgent": [
        r"urgent",
        r"deadline",
        r"action.*required",
        r"verify.*account"
    ]
}

def parse_email_log():
    """Parse email log for recent arrivals."""
    if not EMAIL_FILE.exists():
        return {"tickets": 0, "jobs": 0, "urgent": 0, "details": []}
    
    content = EMAIL_FILE.read_text()
    results = {"tickets": 0, "jobs": 0, "urgent": 0, "details": []}
    
    for line in content.split('\n'):
        line_lower = line.lower()
        for category, patterns in PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, line_lower):
                    if category == "ticket":
                        results["tickets"] += 1
                        results["details"].append(f"✅ {line[:100]}")
                    elif category == "job":
                        results["jobs"] += 1
                        results["details"].append(f"📧 {line[:100]}")
                    elif category == "urgent":
                        results["urgent"] += 1
                        results["details"].append(f"⚠️ {line[:100]}")
    
    return results

def main():
    """Run email triage."""
    results = parse_email_log()
    
    print(f"\n📬 Email Triage — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"  Ticket Confirmations: {results['tickets']}")
    print(f"  Job Emails: {results['jobs']}")
    print(f"  Urgent Items: {results['urgent']}")
    
    if results["details"]:
        print("\n📋 Details:")
        for d in results["details"][:10]:
            print(f"  {d}")

if __name__ == "__main__":
    main()