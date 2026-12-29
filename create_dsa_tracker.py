#!/usr/bin/env python3
"""Create DSA Pattern Mastery Tracker in Notion"""

from notion_client import NotionClient
from datetime import datetime

def create_dsa_tracker():
    client = NotionClient()
    
    # Create page in Tasks database with DSA tracker properties
    properties = {
        "Name": client.build_title("DSA Pattern Mastery Tracker"),
        "Status": client.build_select("Active"),
        "Due": client.build_date(datetime.now().strftime("%Y-%m-%d")),
        "Description": client.build_rich_text("Track solved problems by platform, difficulty, and pattern. Columns: Problem ID, Platform, Difficulty, Status, Date, Pattern Tags.")
    }
    
    page = client.create_page(
        database_id="27f006db-c6cf-4fc3-a43f-5f9daf78657d",  # Tasks database
        properties=properties
    )
    
    return page

if __name__ == "__main__":
    page = create_dsa_tracker()
    print(f"✅ Created: {page.id}")
    print(f"Link: {page.url}")