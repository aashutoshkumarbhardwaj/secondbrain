#!/usr/bin/env python3
import json
from notion_client import NotionClient, HEADERS, NOTION_API_BASE
import requests
from datetime import datetime

client = NotionClient()

today = datetime.now().strftime("%Y-%m-%d")

# 1. DAILY CHECKLIST PAGE
daily_page = {
    "parent": {"type": "database_id", "database_id": "27f006db-c6cf-4fc3-a43f-5f9daf78657d"},
    "properties": {
        "Task name": {"title": [{"text": {"content": "📅 DAILY CHECKLIST - " + today}}]},
        "Summary": {"rich_text": [{"text": {"content": "Daily tasks, health tracking, reflection"}}]},
        "Assignee": {"rich_text": [{"text": {"content": "Hermes"}}]}
    },
    "children": [
        # Header
        {"object": "block", "type": "heading_1", "heading_1": {"rich_text": [{"text": {"content": "📅 DAILY CHECKLIST"}}], "to_do": {"rich_text": [{"text": {"content": "DAYS PLANS"}}], "checked": False}, "to_do": {"rich_text": [{"text": {"content": "DAYS PLANS"}}], "checked": False}}},
        {"object": "block", "type": "divider", "divider": {}},
        # Daily Tasks Section
        {"object": "block", "type": "heading_2", "heading_2": {"rich_text": [{"text": {"content": "🎯 DAILY TASKS"}}]}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Job Applications: 20+ targets"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "DSA: 3 problems (LeetCode/Codeforces/CodeChef)"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Build Work: 2 hours Build Lane #1"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Content: Journal synthesis"}}], "checked": False}},
        {"object": "block", "type": "divider", "divider": {}},
        # Health Section
        {"object": "block", "type": "heading_2", "heading_2": {"rich_text": [{"text": {"content": "💪 HEALTH TRACKING"}}]}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Workout: 45 min (AM schedule)"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Minoxidil: Morning dose"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Minoxidil: Evening dose"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Skincare: AM routine"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Skincare: PM routine"}}], "checked": False}},
        {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": "Sleep: By 11:30 PM"}}], "checked": False}},
        {"object": "block", "type": "divider", "divider": {}},
        # Reflection Section
        {"object": "block", "type": "heading_2", "heading_2": {"rich_text": [{"text": {"content": "📝 DAILY REFLECTION"}}]}},
        {"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"text": {"content": "Morning win:"}}]}}
    ]
}

# 2. WEEKLY PLANNING PAGE
weekly_page = {
    "parent": {"type": "database_id", "database_id": "27f006db-c6cf-4fc3-a43f-5f9daf78657d"},
    "properties": {
        "Task name": {"title": [{"text": {"content": "📆 WEEKLY PLANNING - " + today}}]},
        "Summary": {"rich_text": [{"text": {"content": "Weekly goals, projects, reviews"}}]},
        "Assignee": {"rich_text": [{"text": {"content": "Hermes"}}]}
    },
    "children": [
        {"object": "block", "type": "heading_1", "heading_1": {"rich_text": [{"text": {"content": "📆 WEEKLY PLANNING"}}]}},
        {"object": "block", "type": "divider", "divider": {}},
        {"object": "block", "type": "heading_2", "heading_2": {"rich_text": [{"text": {"content": "🎯 WEEKLY GOALS"}}]}},
        {"object": "block", "type": "bulleted_list_item", "bulleted_list_item": {"rich_text": [{"text": {"content": "Job Apps: 140+ (20+/day)"}}]}}
    ]
}