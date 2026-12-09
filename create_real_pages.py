#!/usr/bin/env python3
from notion_client import NotionClient
from datetime import datetime

client = NotionClient()
today = datetime.now().strftime("%Y-%m-%d")

# 1. DAILY CHECKLIST
daily_properties = {
    "Task name": {"title": [{"text": {"content": "📅 DAILY CHECKLIST - " + today}}]},
    "Summary": {"rich_text": [{"text": {"content": "Complete daily tracking with real tasks"}}]},
    "Due": {"date": {"start": today}}
}

# 2. WEEKLY PLANNING  
weekly_properties = {
    "Task name": {"title": [{"text": {"content": "📆 WEEKLY PLANNING"}}]},
    "Summary": {"rich_text": [{"text": {"content": "Weekly planning with real targets"}}]},
    "Due": {"date": {"start": "2026-12-16"}}  # End of this week
}

# 3. MONTHLY GOALS
monthly_properties = {
    "Task name": {"title": [{"text": {"content": "📅 MONTHLY GOALS"}}]},
    "Summary": {"rich_text": [{"text": {"content": "Monthly targets and milestones"}}]},
    "Due": {"date": {"start": "2026-12-31"}}  # End of month
}

# Create all three pages
pages = [
    ("Daily Checklist", daily_properties),
    ("Weekly Planning", weekly_properties),
    ("Monthly Goals", monthly_properties)
]

for name, props in pages:
    try:
        page = client.create_page("27f006db-c6cf-4fc3-a43f-5f9daf78657d", props)
        print(f"✅ {name}: Created page {page.id}")
    except Exception as e:
        print(f"❌ {name}: {e}")