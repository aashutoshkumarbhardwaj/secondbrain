#!/usr/bin/env python3
import json
from notion_client import NotionClient, HEADERS, NOTION_API_BASE
import requests
from datetime import datetime

client = NotionClient()

# Update Harmies page (single reusable page)
PAGE_ID = "43171e5e-8824-817e-860f-fc12f5dfdb58"

today = datetime.now().strftime("%Y-%m-%d")

# Build updated content
children = [
    # Header
    {
        "object": "block",
        "type": "heading_1",
        "heading_1": {"rich_text": [{"text": {"content": "🌟 Harmies - Central Dashboard"}}]}
    },
    # Date stamp
    {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": [{"text": {"content": "Updated: " + today}}]}
    },
    {"object": "block", "type": "divider", "divider": {}},
    
    # TODAY'S PLANS - Reusable section
    {
        "object": "block",
        "type": "heading_2",
        "heading_2": {"rich_text": [{"text": {"content": "DAYS PLANS"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "Career: 20+ job applications"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "Build: ATS Extension progress"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "DSA: 3 problems (LeetCode/Codeforces/CodeChef)"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "Learning: Back of the Napkin chapter"}}]}
    },
    
    # TODAY'S CHECKLIST - Reusable checkboxes
    {
        "object": "block",
        "type": "divider",
        "divider": {}
    },
    {
        "object": "block",
        "type": "heading_2",
        "heading_2": {"rich_text": [{"text": {"content": "TODAYS CHECKLIST"}}]}
    },
    {
        "object": "block",
        "type": "to_do",
        "to_do": {"rich_text": [{"text": {"content": "Review yesterday's goals"}}], "checked": False}
    },
    {
        "object": "block",
        "type": "to_do",
        "to_do": {"rich_text": [{"text": {"content": "Check job applications (20+ target)"}}], "checked": False}
    },
    {
        "object": "block",
        "type": "to_do",
        "to_do": {"rich_text": [{"text": {"content": "DSA: 1 LeetCode + 1 codeforces + 1 codechef"}}], "checked": False}
    },
    {
        "object": "block",
        "type": "to_do",
        "to_do": {"rich_text": [{"text": {"content": "Project work (2 hrs Build Lane #1)"}}], "checked": False}
    },
    {
        "object": "block",
        "type": "to_do",
        "to_do": {"rich_text": [{"text": {"content": "Content: Journal synthesis"}}], "checked": False}
    },
    
    # HEALTH TRACKING - Reusable
    {
        "object": "block",
        "type": "divider",
        "divider": {}
    },
    {
        "object": "block",
        "type": "heading_2",
        "heading_2": {"rich_text": [{"text": {"content": "HEALTH TRACKING"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "Workout: 45 min (AM schedule)"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "Minoxidil: 2x/day (Morning + Evening)"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "Skincare: AM + PM routine"}}]}
    },
    {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": [{"text": {"content": "Sleep: By 11:30 PM"}}]}
    },
    
    # DAILY REFLECTION - Reusable
    {
        "object": "block",
        "type": "divider",
        "divider": {}
    },
    {
        "object": "block",
        "type": "heading_2",
        "heading_2": {"rich_text": [{"text": {"content": "DAILY REFLECTION"}}]}
    },
    {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": [{"text": {"content": "What is your morning win? Any engineer moments? What is your energy level?"}}]}
    },
    
    # WEEKLY/TIMELINE INFO
    {
        "object": "block",
        "type": "divider",
        "divider": {}
    },
    {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": [{"text": {"content": "Edit this same page daily. Checkboxes get unchecked automatically each day."}}]}
    }
]

# Replace all blocks (needs to be done via PATCH to /blocks/{id}/children)
response = requests.patch(
    "https://api.notion.com/v1/blocks/" + PAGE_ID + "/children",
    headers=HEADERS,
    json={"children": children}
)

print("Status:", response.status_code)
if response.status_code == 200:
    print("Harmies Hub updated successfully!")
    print("Single reusable page - edit daily for plans/checklist")
else:
    print("Error:", response.text)