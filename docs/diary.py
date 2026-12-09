#!/usr/bin/env python3
"""
Digital Diary for Ashu — Auto-categorized, priority-tagged, git-synced.
Usage:
  python3 diary.py --action add|doing|done|read|reclassify|note --category TYPE --priority high|low --title "..." --note "..."

Categories: Reading, DSA, Study, Jobs, Dev, Workout, Routine (auto-creates new ones)
Priority: high (Important) / low (Less Important)
"""
import argparse, json, sys, subprocess, os
from datetime import datetime
from pathlib import Path

DIARY_FILE = Path("/root/secondbrain/docs/diary.json")
VALID_ACTIONS = {"add", "doing", "done", "read", "reclassify", "note"}
DEFAULT_CATEGORIES = {"Reading", "DSA", "Study", "Jobs", "Dev", "Workout", "Routine"}

def load_diary():
    if DIARY_FILE.exists():
        try:
            return json.loads(DIARY_FILE.read_text())
        except json.JSONDecodeError:
            return {"entries": []}
    return {"entries": []}

def save_diary(data):
    DIARY_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False))

def git_sync(msg: str):
    """Commit and push diary.json to GitHub."""
    try:
        repo_root = Path("/root/secondbrain")
        subprocess.run(["git", "add", "docs/diary.json"], cwd=repo_root, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", msg], cwd=repo_root, check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], cwd=repo_root, check=True, capture_output=True)
        print(f"✅ Synced to GitHub: {msg}")
    except subprocess.CalledProcessError as e:
        print(f"⚠️ Git sync failed (offline?): {e.stderr.decode().strip() if e.stderr else e}")

def infer_category(title: str, note: str) -> str:
    """Simple keyword-based category inference."""
    text = (title + " " + note).lower()
    if any(k in text for k in ["leetcode", "codeforces", "codechef", "dsa", "algorithm", "two pointer", "sliding window"]):
        return "DSA"
    if any(k in text for k in ["job", "apply", "application", "jd", "interview", "ats", "resume"]):
        return "Jobs"
    if any(k in text for k in ["read", "article", "paper", "book", "doc", "blog", "newsletter"]):
        return "Reading"
    if any(k in text for k in ["study", "learn", "course", "video", "lecture", "roadmap", "ai engineer"]):
        return "Study"
    if any(k in text for k in ["workout", "gym", "exercise", "strength", "minoxidil", "skincare", "sleep"]):
        return "Workout"
    if any(k in text for k in ["code", "build", "dev", "extension", "fastapi", "react", "next", "langchain", "faiss", "chrome"]):
        return "Dev"
    if any(k in text for k in ["wake", "morning", "tea", "routine", "sync", "plan", "journal", "heal"]):
        return "Routine"
    return "Routine"  # default

def main():
    parser = argparse.ArgumentParser(description="Digital Diary CLI")
    parser.add_argument("--action", required=True, choices=list(VALID_ACTIONS))
    parser.add_argument("--category", default="")
    parser.add_argument("--priority", choices=["high", "low"], default="high")
    parser.add_argument("--title", required=True)
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    data = load_diary()
    now = datetime.now().isoformat(timespec="seconds")

    # Auto-infer category if not provided (except for 'note' action)
    category = args.category.strip() if args.category else ""
    if not category and args.action != "note":
        category = infer_category(args.title, args.note)

    # Priority auto-split for common high-priority types
    priority = args.priority
    if args.action in {"add", "doing"} and category in {"DSA", "Jobs", "Study"} and priority == "high":
        pass  # keep high
    elif args.action in {"add", "doing"} and category in {"Reading", "Routine"} and priority == "low":
        pass  # keep low

    entry = {
        "id": len(data["entries"]) + 1,
        "action": args.action,
        "category": category or "Routine",
        "priority": priority,
        "title": args.title.strip(),
        "note": args.note.strip(),
        "timestamp": now,
    }

    # For reclassify: find by title keyword and update
    if args.action == "reclassify":
        keyword = args.title.lower()
        for e in data["entries"]:
            if keyword in e["title"].lower():
                e["category"] = category or e["category"]
                e["priority"] = priority
                e["note"] = f"[Reclassified] {args.note}" if args.note else e["note"]
                print(f"🔄 Reclassified: {e['title']} → {e['category']} ({e['priority']})")
                break
        else:
            print(f"❌ No entry found matching '{args.title}'")
            sys.exit(1)
    else:
        data["entries"].append(entry)
        print(f"✅ [{entry['category']}] {entry['priority'].upper()} — {entry['title']}")

    save_diary(data)

    # Auto git sync on every write
    git_sync(f"Diary: {args.action} — {args.title[:50]}")

if __name__ == "__main__":
    main()