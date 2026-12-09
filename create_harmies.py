#!/usr/bin/env python3
import json
from notion_client import NotionClient, HEADERS, NOTION_API_BASE
import requests

client = NotionClient()

# Create Harmies page - use title property since that's the main one
page_payload = {
    "parent": {"type": "database_id", "database_id": "27f006db-c6cf-4fc3-a43f-5f9daf78657d"},
    "properties": {
        "Task name": {"title": [{"text": {"content": "🌟 Harmies - Central Dashboard"}}]},
        "Summary": {"rich_text": [{"text": {"content": "Central hub for career, build, DSA, health tracking"}}]}
    },
    "children": [
        {
            "object": "block",
            "type": "heading_1",
            "heading_1": {"rich_text": [{"text": {"content": "🌟 Harmies - Central Dashboard"}}]}
        },
        {
            "object": "block",
            "type": "paragraph",
            "paragraph": {"rich_text": [{"text": {"content": "Your unified workspace for career, content, health, and projects"}}]}
        },
        {
            "object": "block",
            "type": "divider",
            "divider": {}
        },
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": [{"text": {"content": "🎯 Career Track"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "📊 Job Tracker Applications (140+/week target)"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "🎯 Internship Applications"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "🔗 Job Application Engine (automated follow-ups)"}}]}
        },
        {
            "object": "block",
            "type": "divider",
            "divider": {}
        },
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": [{"text": {"content": "💻 Build Projects"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "🚀 Chrome Extension ATS Optimizer"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "📚 Second Brain HF Space (RAG pipeline)"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "📝 Journal & Daily Notes"}}]}
        },
        {
            "object": "block",
            "type": "divider",
            "divider": {}
        },
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": [{"text": {"content": "🧠 DSA & Learning"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "📖 Reading List (Back of the Napkin, CS224n)"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "🧮 DSA Problems (15/week: Two Pointers, Sliding Window)"}}]}
        },
        {
            "object": "block",
            "type": "divider",
            "divider": {}
        },
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": [{"text": {"content": "💪 Health & Routine"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "💪 Workout (45 min, AM) + 6/7 target"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "🧴 Minoxidil 2x/day (45+ day streak)"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "🧼 Skincare AM/PM + De-puffing routine"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "🌙 Sleep by 11:30 PM"}}]}
        },
        {
            "object": "block",
            "type": "divider",
            "divider": {}
        },
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {"rich_text": [{"text": {"content": "📊 Weekly Metrics"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "Applications: 20+/day | 140+/week"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "DSA: 3 problems/day (LeetCode + Codeforces + CodeChef)"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "Content: 7 Reels + 21 Tweets/week"}}]}
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": "Projects: ATS Extension shipping"}}]}
        },
        {
            "object": "block",
            "type": "callout",
            "callout": {
                "icon": {"type": "emoji", "emoji": "✅"},
                "color": "default",
                "rich_text": [{"text": {"content": "Updated daily by Hermes Agent • Next sync: 10:00 AM IST"}}]
            }
        }
    ]
}

response = requests.post(f"{NOTION_API_BASE}/pages", headers=HEADERS, json=page_payload)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    print("✅ Harmies Hub created successfully!")
    print(f"Page ID: {response.json()['id']}")
else:
    print(f"Error: {response.text}")