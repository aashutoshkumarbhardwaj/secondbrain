#!/usr/bin/env python3
"""
Notion Client for Hermes Agent
Full CRUD + Search + Sync helpers for Notion API
"""

import os
import json
import time
from pathlib import Path
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass, asdict
import requests
from dotenv import load_dotenv

# Load env
load_dotenv(Path(__file__).parent / ".hermes" / ".env", override=True)

NOTION_TOKEN = os.getenv("NOTION_TOKEN")
NOTION_API_BASE = "https://api.notion.com/v1"
NOTION_VERSION = "2022-06-28"

HEADERS = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Notion-Version": NOTION_VERSION,
    "Content-Type": "application/json",
}


@dataclass
class NotionDatabase:
    id: str
    title: str
    properties: Dict[str, Any]
    url: str


@dataclass
class NotionPage:
    id: str
    properties: Dict[str, Any]
    url: str
    created_time: str
    last_edited_time: str


class NotionClient:
    def __init__(self, token: Optional[str] = None):
        self.token = token or NOTION_TOKEN
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        url = f"{NOTION_API_BASE}{endpoint}"
        response = self.session.request(method, url, **kwargs)
        if response.status_code >= 400:
            raise Exception(f"Notion API error {response.status_code}: {response.text}")
        return response.json() if response.content else {}

    # ==================== DATABASE OPERATIONS ====================

    def list_databases(self) -> List[NotionDatabase]:
        """List all databases the integration has access to"""
        result = self._request("POST", "/search", json={
            "filter": {"property": "object", "value": "database"}
        })
        databases = []
        for db in result.get("results", []):
            title = ""
            if db.get("title"):
                title = "".join([t.get("plain_text", "") for t in db["title"]])
            databases.append(NotionDatabase(
                id=db["id"],
                title=title or "Untitled",
                properties=db.get("properties", {}),
                url=db.get("url", "")
            ))
        return databases

    def get_database(self, database_id: str) -> NotionDatabase:
        """Get database schema"""
        db = self._request("GET", f"/databases/{database_id}")
        title = ""
        if db.get("title"):
            title = "".join([t.get("plain_text", "") for t in db["title"]])
        return NotionDatabase(
            id=db["id"],
            title=title or "Untitled",
            properties=db.get("properties", {}),
            url=db.get("url", "")
        )

    def query_database(
        self,
        database_id: str,
        filter_: Optional[Dict] = None,
        sorts: Optional[List[Dict]] = None,
        page_size: int = 100,
        start_cursor: Optional[str] = None
    ) -> Dict[str, Any]:
        """Query database with filters and sorts"""
        payload = {"page_size": page_size}
        if filter_:
            payload["filter"] = filter_
        if sorts:
            payload["sorts"] = sorts
        if start_cursor:
            payload["start_cursor"] = start_cursor
        return self._request("POST", f"/databases/{database_id}/query", json=payload)

    def query_database_all(
        self,
        database_id: str,
        filter_: Optional[Dict] = None,
        sorts: Optional[List[Dict]] = None,
        max_pages: int = 1000
    ) -> List[Dict[str, Any]]:
        """Query all pages from database (handles pagination)"""
        all_results = []
        cursor = None
        while len(all_results) < max_pages:
            result = self.query_database(database_id, filter_, sorts, 100, cursor)
            all_results.extend(result.get("results", []))
            if not result.get("has_more"):
                break
            cursor = result.get("next_cursor")
            time.sleep(0.1)  # Rate limit
        return all_results[:max_pages]

    # ==================== PAGE OPERATIONS ====================

    def get_page(self, page_id: str) -> NotionPage:
        """Get page metadata"""
        page = self._request("GET", f"/pages/{page_id}")
        return NotionPage(
            id=page["id"],
            properties=page.get("properties", {}),
            url=page.get("url", ""),
            created_time=page.get("created_time", ""),
            last_edited_time=page.get("last_edited_time", "")
        )

    def get_page_blocks(self, block_id: str, page_size: int = 100) -> List[Dict]:
        """Get all blocks (content) of a page"""
        all_blocks = []
        cursor = None
        while True:
            params = {"page_size": page_size}
            if cursor:
                params["start_cursor"] = cursor
            result = self._request("GET", f"/blocks/{block_id}/children", params=params)
            all_blocks.extend(result.get("results", []))
            if not result.get("has_more"):
                break
            cursor = result.get("next_cursor")
        return all_blocks

    def create_page(
        self,
        database_id: str,
        properties: Dict[str, Any],
        children: Optional[List[Dict]] = None,
        icon: Optional[Dict] = None,
        cover: Optional[Dict] = None
    ) -> NotionPage:
        """Create a new page in a database"""
        payload = {
            "parent": {"database_id": database_id},
            "properties": properties,
        }
        if children:
            payload["children"] = children
        if icon:
            payload["icon"] = icon
        if cover:
            payload["cover"] = cover

        page = self._request("POST", "/pages", json=payload)
        return NotionPage(
            id=page["id"],
            properties=page.get("properties", {}),
            url=page.get("url", ""),
            created_time=page.get("created_time", ""),
            last_edited_time=page.get("last_edited_time", "")
        )

    def update_page(self, page_id: str, properties: Dict[str, Any]) -> NotionPage:
        """Update page properties"""
        page = self._request("PATCH", f"/pages/{page_id}", json={"properties": properties})
        return NotionPage(
            id=page["id"],
            properties=page.get("properties", {}),
            url=page.get("url", ""),
            created_time=page.get("created_time", ""),
            last_edited_time=page.get("last_edited_time", "")
        )

    def append_blocks(self, block_id: str, children: List[Dict]) -> Dict:
        """Append blocks to a page"""
        return self._request("PATCH", f"/blocks/{block_id}/children", json={"children": children})

    # ==================== SEARCH ====================

    def search(self, query: str, filter_: Optional[Dict] = None, page_size: int = 10) -> List[Dict]:
        """Search across workspace"""
        payload = {"query": query, "page_size": page_size}
        if filter_:
            payload["filter"] = filter_
        result = self._request("POST", "/search", json=payload)
        return result.get("results", [])

    # ==================== HELPER: PROPERTY BUILDERS ====================

    @staticmethod
    def build_title(text: str) -> Dict:
        return {"title": [{"text": {"content": text}}]}

    @staticmethod
    def build_rich_text(text: str) -> Dict:
        return {"rich_text": [{"text": {"content": text}}]}

    @staticmethod
    def build_number(value: Union[int, float]) -> Dict:
        return {"number": value}

    @staticmethod
    def build_select(name: str) -> Dict:
        return {"select": {"name": name}}

    @staticmethod
    def build_multi_select(names: List[str]) -> Dict:
        return {"multi_select": [{"name": n} for n in names]}

    @staticmethod
    def build_date(start: str, end: Optional[str] = None, time_zone: Optional[str] = None) -> Dict:
        date_obj = {"start": start}
        if end:
            date_obj["end"] = end
        if time_zone:
            date_obj["time_zone"] = time_zone
        return {"date": date_obj}

    @staticmethod
    def build_checkbox(value: bool) -> Dict:
        return {"checkbox": value}

    @staticmethod
    def build_url(url: str) -> Dict:
        return {"url": url}

    @staticmethod
    def build_email(email: str) -> Dict:
        return {"email": email}

    @staticmethod
    def build_phone(phone: str) -> Dict:
        return {"phone_number": phone}

    @staticmethod
    def build_relation(page_ids: List[str]) -> Dict:
        return {"relation": [{"id": pid} for pid in page_ids]}

    @staticmethod
    def build_files(file_urls: List[str]) -> Dict:
        return {"files": [{"name": f"file_{i}", "type": "external", "external": {"url": url}} for i, url in enumerate(file_urls)]}

    # ==================== HELPER: BLOCK BUILDERS ====================

    @staticmethod
    def build_heading(text: str, level: int = 1) -> Dict:
        return {
            "object": "block",
            "type": f"heading_{level}",
            f"heading_{level}": {"rich_text": [{"text": {"content": text}}]}
        }

    @staticmethod
    def build_paragraph(text: str) -> Dict:
        return {
            "object": "block",
            "type": "paragraph",
            "paragraph": {"rich_text": [{"text": {"content": text}}]}
        }

    @staticmethod
    def build_bulleted_list(text: str) -> Dict:
        return {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {"rich_text": [{"text": {"content": text}}]}
        }

    @staticmethod
    def build_numbered_list(text: str) -> Dict:
        return {
            "object": "block",
            "type": "numbered_list_item",
            "numbered_list_item": {"rich_text": [{"text": {"content": text}}]}
        }

    @staticmethod
    def build_code(code: str, language: str = "python") -> Dict:
        return {
            "object": "block",
            "type": "code",
            "code": {"rich_text": [{"text": {"content": code}}], "language": language}
        }

    @staticmethod
    def build_divider() -> Dict:
        return {"object": "block", "type": "divider", "divider": {}}

    @staticmethod
    def build_callout(text: str, icon: str = "💡", color: str = "default") -> Dict:
        return {
            "object": "block",
            "type": "callout",
            "callout": {
                "rich_text": [{"text": {"content": text}}],
                "icon": {"type": "emoji", "emoji": icon},
                "color": color
            }
        }

    # ==================== SYNC HELPERS ====================

    def sync_job_applications(
        self,
        database_id: str,
        jobs: List[Dict],
        idempotency_key: str = "source_url"
    ) -> Dict[str, int]:
        """Sync job applications to Notion (upsert by idempotency key)"""
        existing = self.query_database_all(database_id)
        existing_map = {}
        for page in existing:
            props = page.get("properties", {})
            key_val = None
            if idempotency_key in props:
                prop = props[idempotency_key]
                if prop.get("type") == "url":
                    key_val = prop.get("url")
                elif prop.get("type") == "rich_text":
                    key_val = "".join([t.get("plain_text", "") for t in prop.get("rich_text", [])])
            if key_val:
                existing_map[key_val] = page["id"]

        created = 0
        updated = 0
        for job in jobs:
            key_val = job.get(idempotency_key)
            props = self._job_to_properties(job)

            if key_val and key_val in existing_map:
                self.update_page(existing_map[key_val], props)
                updated += 1
            else:
                self.create_page(database_id, props)
                created += 1
            time.sleep(0.1)

        return {"created": created, "updated": updated}

    def _job_to_properties(self, job: Dict) -> Dict:
        """Convert job dict to Notion properties"""
        props = {}
        if job.get("title"):
            props["Title"] = self.build_title(job["title"])
        if job.get("company"):
            props["Company"] = self.build_rich_text(job["company"])
        if job.get("location"):
            props["Location"] = self.build_rich_text(job["location"])
        if job.get("source_url"):
            props["Source URL"] = self.build_url(job["source_url"])
        if job.get("status"):
            props["Status"] = self.build_select(job["status"])
        if job.get("tags"):
            props["Tags"] = self.build_multi_select(job["tags"])
        if job.get("applied_date"):
            props["Applied Date"] = self.build_date(job["applied_date"])
        if job.get("salary"):
            props["Salary"] = self.build_rich_text(job["salary"])
        if job.get("description"):
            props["Description"] = self.build_rich_text(job["description"])
        if job.get("notes"):
            props["Notes"] = self.build_rich_text(job["notes"])
        return props

    def sync_tasks(
        self,
        database_id: str,
        tasks: List[Dict],
        idempotency_key: str = "notion_id"
    ) -> Dict[str, int]:
        """Sync tasks to Notion (for TickTick/Obsidian sync)"""
        existing = self.query_database_all(database_id)
        existing_map = {}
        for page in existing:
            props = page.get("properties", {})
            if "Notion ID" in props:
                notion_id = "".join([t.get("plain_text", "") for t in props["Notion ID"].get("rich_text", [])])
                if notion_id:
                    existing_map[notion_id] = page["id"]

        created = 0
        updated = 0
        for task in tasks:
            task_id = task.get(idempotency_key) or task.get("id")
            props = self._task_to_properties(task)

            if task_id and task_id in existing_map:
                self.update_page(existing_map[task_id], props)
                updated += 1
            else:
                new_page = self.create_page(database_id, props)
                created += 1
            time.sleep(0.1)

        return {"created": created, "updated": updated}

    def _task_to_properties(self, task: Dict) -> Dict:
        props = {}
        if task.get("title"):
            props["Title"] = self.build_title(task["title"])
        if task.get("description"):
            props["Description"] = self.build_rich_text(task["description"])
        if task.get("status"):
            props["Status"] = self.build_select(task["status"])
        if task.get("priority"):
            props["Priority"] = self.build_select(task["priority"])
        if task.get("due_date"):
            props["Due Date"] = self.build_date(task["due_date"])
        if task.get("tags"):
            props["Tags"] = self.build_multi_select(task["tags"])
        if task.get("project"):
            props["Project"] = self.build_rich_text(task["project"])
        if task.get("notion_id"):
            props["Notion ID"] = self.build_rich_text(task["notion_id"])
        if task.get("tick_tick_id"):
            props["TickTick ID"] = self.build_rich_text(task["tick_tick_id"])
        return props


def main():
    import sys
    if len(sys.argv) < 2:
        print("Usage: python notion_client.py <command> [args...]")
        print("Commands: list-dbs, get-db <id>, query <db_id>, search <query>, test")
        return

    client = NotionClient()
    cmd = sys.argv[1]

    if cmd == "list-dbs":
        dbs = client.list_databases()
        for db in dbs:
            print(f"  {db.id} — {db.title}")
            print(f"    Properties: {list(db.properties.keys())}")
            print()

    elif cmd == "get-db":
        if len(sys.argv) < 3:
            print("Usage: python notion_client.py get-db <database_id>")
            return
        db = client.get_database(sys.argv[2])
        print(json.dumps(asdict(db), indent=2))

    elif cmd == "query":
        if len(sys.argv) < 3:
            print("Usage: python notion_client.py query <database_id>")
            return
        results = client.query_database_all(sys.argv[2])
        for page in results[:5]:
            props = page.get("properties", {})
            title = ""
            for k, v in props.items():
                if v.get("type") == "title":
                    title = "".join([t.get("plain_text", "") for t in v.get("title", [])])
                    break
            print(f"  {page['id']} — {title}")

    elif cmd == "search":
        if len(sys.argv) < 3:
            print("Usage: python notion_client.py search <query>")
            return
        results = client.search(" ".join(sys.argv[2:]))
        for r in results:
            print(f"  {r['id']} — {r.get('object', 'unknown')}")

    elif cmd == "test":
        print("Testing Notion connection...")
        dbs = client.list_databases()
        print(f"✅ Connected! Found {len(dbs)} databases")
        for db in dbs:
            print(f"  - {db.title} ({db.id})")


if __name__ == "__main__":
    main()