#!/usr/bin/env python3
"""
Firecrawl Integration Script
Extracts clean content from URLs for your Second Brain vault
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

try:
    from firecrawl import FirecrawlApp
except ImportError:
    print("Firecrawl package not installed. Run: pipx install firecrawl-py")
    sys.exit(1)

FIRECRAWL_KEY = os.getenv("FIRECRAWL_API_KEY", "")
if not FIRECRAWL_KEY:
    print("ERROR: FIRECRAWL_API_KEY not found in environment")
    sys.exit(1)

VAULT_ROOT = Path("/root/secondbrain/obsidian-vault")
FLEETING_DIR = VAULT_ROOT / "fleeting"

def scrape_url(url: str) -> dict:
    """Scrape URL and return structured content."""
    app = FirecrawlApp(api_key=FIRECRAWL_KEY)
    result = app.scrape_url(url)
    return result

def extract_linkedin_data(result: dict) -> str:
    """Parse LinkedIn profile into structured markdown."""
    data = result
    
    # Extract structured fields
    title = data.get("title", "LinkedIn Profile")
    profile_url = data.get("url", "")
    
    # Get skills
    skills = data.get("skills", [])
    skills_text = "\n".join(f"- {s}" for s in skills[:20]) if skills else "N/A"
    
    # Get experience
    experience = data.get("experience", [])
    exp_text = "\n".join([
        f"#### {exp.get('title', 'N/A')} @ {exp.get('company', 'N/A')}\n{', '.join(exp.get('responsibilities', []))}"
        for exp in exp[:3]
    ]) if experience else "N/A"
    
    # Get education
    education = data.get("education", [])
    edu_text = "\n".join([e.get("institution", "N/A") for e in education])
    
    # Get metrics
    metrics = data.get("metrics", {})
    metrics_text = json.dumps(metrics, indent=2) if metrics else "N/A"
    
    return f"""---
title: "LinkedIn Extract — Shrey Singh"
date: {datetime.now().strftime("%Y-%m-%d")}
tags:
  - linkedin
  - research
  - competitive-analysis
source: "{profile_url}"
extracted_by: firecrawl
---

# LinkedIn Profile: Shrey Singh

## Key Metrics
{metrics_text}

## Title
{title}

## Skills
{skills_text}

## Experience (Top 3)
{exp_text if exp_text else "N/A"}

## Education
{edu_text}

## Key Takeaway
What he/she does better:
- 

What I can learn:
- 

---

## Full Raw Data
```json
{json.dumps(data, indent=2)}
```"""


def extract_jd(result: dict) -> str:
    """Parse Job Description into structured markdown."""
    data = result
    
    return f"""---
title: "JD Extract — {data.get('title', 'Job Description')}"
date: {datetime.now().strftime("%Y-%m-%d")}
tags:
  - jD
  - job-description
  - research
source: "{data.get('url', '')}"
extracted_by: firecrawl
---

# Job Description: {data.get('title', 'N/A')}

## Company
{data.get('meta', {}).get('company', 'N/A')}

## URL
{data.get('url', 'N/A')}

## Extracted Content

### Responsibilities
{chr(10).join(f"- {r}" for r in data.get('responsibilities', [])) or 'N/A'}

### Requirements
{chr(10).join(f"- {r}" for r in data.get('requirements', [])) or 'N/A'}

### Why This Matters
- How this role aligns with my Build Lanes
- Skills match + gaps
- Application strategy insight

### Action Items
- [ ] Update resume for keywords
- [ ] Customize cover letter hook
- [ ] Find alumni at company
- [ ] Schedule application

---

## Raw Data
```json
{json.dumps(data, indent=2)[:5000]}
```
"""


def main():
    if len(sys.argv) < 2:
        print("Usage: python firecrawl_sync.py <url> [type]")
        print("Types: linkedin, jd (default: auto-detect)")
        sys.exit(1)
    
    url = sys.argv[1]
    extract_type = sys.argv[2] if len(sys.argv) > 2 else "auto"
    
    print(f"🔍 Scraping: {url}")
    
    result = scrape_url(url)
    if not result:
        print("ERROR: Scrape failed")
        sys.exit(1)
    
    # Determine type if auto
    if extract_type == "auto":
        extract_type = "linkedin" if "linkedin.com/in" in url else "jd"
    
    # Generate content
    if extract_type == "linkedin":
        content = extract_linkedin_data(result)
        filename = f"linkedin_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
    else:
        content = extract_jd(result)
        company = result.get('meta', {}).get('company', 'unknown').replace(' ', '_')
        filename = f"jd_{company}_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
    
    # Write to fleeting
    FLEETING_DIR.mkdir(parents=True, exist_ok=True)
    output_path = FLEETING_DIR / filename
    output_path.write_text(content)
    
    print(f"✅ Saved to: {output_path}")
    print(f"📝 Preview:\n{content[:500]}...")


if __name__ == "__main__":
    main()