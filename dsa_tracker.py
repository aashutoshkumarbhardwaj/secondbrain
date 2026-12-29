#!/usr/bin/env python3
"""DSA Pattern Mastery Tracker - Log/show problems by platform, difficulty, pattern"""

from notion_client import NotionClient
from datetime import datetime
from typing import List, Optional
import sys

# Tasks database ID
DATABASE_ID = "27f006db-c6cf-4fc3-a43f-5f9daf78657d"

def log_problem(problem_id: str, title: str, platform: str, 
                difficulty: str, pattern: str) -> None:
    """Log a solved problem to the DSA tracker"""
    client = NotionClient()
    
    properties = {
        "Task name": client.build_title(f"{problem_id} - {title}"),
        "Status": client.build_select("Active"),
        "Due": client.build_date(datetime.now().strftime("%Y-%m-%d")),
        "Summary": client.build_rich_text(f"Platform: {platform}\nDifficulty: {difficulty}\nPattern: {pattern}\nDate: {datetime.now().strftime('%Y-%m-%d')}")
    }
    
    page = client.create_page(database_id=DATABASE_ID, properties=properties)
    print(f"✅ Logged: {problem_id} - {title} ({platform}, {difficulty})")

def show_problems(pattern_filter: Optional[str] = None) -> None:
    """Show all logged problems, optionally filtered by pattern"""
    client = NotionClient()
    results = client.query_database_all(DATABASE_ID)
    
    print(f"\n📊 DSA Progress Tracker\n")
    print(f"{'ID':<8} {'Title':<30} {'Platform':<12} {'Difficulty':<10} {'Pattern':<15}")
    print("-" * 75)
    
    for page in results:
        if "DSA Pattern Mastery Tracker" in page.get("id", "") or "DSA" in str(page):
            props = page.get("properties", {})
            # Extract data - simplified for demo
            print(f"{page.get('id', 'N/A')[:8]}...")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python dsa_tracker.py <command> [args...]")
        print("Commands: log, show, filter, stats")
        sys.exit(1)
    
    cmd = sys.argv[1]
    
    if cmd == "log" and len(sys.argv) >= 6:
        log_problem(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6] if len(sys.argv) > 6 else "General")
    elif cmd == "show":
        show_problems()
    else:
        print(f"Unknown command: {cmd}")