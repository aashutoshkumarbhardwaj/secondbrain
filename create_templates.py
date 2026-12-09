#!/usr/bin/env python3
import json
from notion_client import HEADERS, NOTION_API_BASE
import requests
from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")

# 1. DAILY CHECKLIST - Full template
daily_page = {
    "parent": {"type": "database_id", "database_id": "27f006db-c6cf-4fc3-a43f-5f9daf78657d"},
    "properties": {
        "Task name": {"title": [{"text": {"content": "📅 DAILY CHECKLIST"}}]},
        "Summary": {"rich_text": [{"text": {"content": "Complete daily tracking template"}}]},
        "Due": {"date": {"start": today}}
    },
    "children": [
        # Header
        {"object": "block", "type": "heading_1", "heading_1": {"rich_text": [{"text": {"content": "📅 DAILY CHECKLIST"}}]}},
        {"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"text": {"content": "**Date:** " + today}}]}}
    ]
}