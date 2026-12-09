#!/usr/bin/env python3
import requests
from notion_client import HEADERS, NOTION_API_BASE
from datetime import datetime, timedelta
import json

today = datetime.now().strftime("%Y-%m-%d")

# Get page IDs from your database
pages_response = requests.get(
    f"{NOTION_API_BASE}/databases/27f006db-c6cf-4fc3-a43f-5f9daf78657d/pages",
    headers=HEADERS,
    params={"page_size": 10}
)

if pages_response.status_code == 200:
    pages = pages_response.json()["results"]
    page_map = {}
    for p in pages:
        name = ""
        if p["properties"]["Task name"]["title"]:
            name = p["properties"]["Task name"]["title"][0]["plain_text"]
        page_map[name] = p["id"]
    
    print(f"Found {len(page_map)} pages:")
    for name, pid in page_map.items():
        print(f"  {name}: {pid}")
    
    daily_id = page_map.get("📅 DAILY CHECKLIST", "")
    weekly_id = page_map.get("📆 WEEKLY PLANNING", "")
    monthly_id = page_map.get("📅 MONTHLY GOALS", "")
    
    print(f"\nDaily ID: {daily_id}")
    print(f"Weekly ID: {weekly_id}")
    print(f"Monthly ID: {monthly_id}")
else:
    print("Error:", pages_response.text)