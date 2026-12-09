#!/usr/bin/env python3
import json
from notion_client import HEADERS, NOTION_API_BASE
import requests
from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")

# Update Harmies page with full template
PAGE_ID = "43171e5e-8824-817e-860f-fc12f5dfdb58"

children = [
    # HEADER
    {"object": "block", "type": "heading_1", "heading_1": {"rich_text": [{"text": {"content": "🌟 HARMIES DASHBOARD"}}]}},
    {"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"text": {"content": "Your unified workspace - updated daily"}}]}},
    {"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"text": {"content": "Last updated: " + today}}]}}
]

response = requests.patch(
    "https://api.notion.com/v1/blocks/" + PAGE_ID + "/children",
    headers=HEADERS,
    json={"children": children}
)

print("Status:", response.status_code)
print("Response:", response.text[:200] if response.status_code != 200 else "Updated")