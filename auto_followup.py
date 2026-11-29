#!/usr/bin/env python3
"""
AI-Powered Job Application Follow-Up Engine
Scans vault for job application notes (tag: #job-application) with status=Applied
and stale (>7 days since last contact). Generates personalized follow-up drafts
in fleeting/ folder.
Cron: Daily 10 AM
"""

import re
import sys
import yaml
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


VAULT_ROOT = Path("/root/secondbrain/obsidian-vault")
FLEETING_DIR = VAULT_ROOT / "fleeting"
JOBS_DIR = VAULT_ROOT / "jobs"  # Optional: dedicated folder for job notes


def parse_frontmatter(content: str) -> tuple[Dict, str]:
    """Parse YAML frontmatter from markdown content."""
    if not content.startswith("---"):
        return {}, content
    
    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}, content
    
    try:
        fm = yaml.safe_load(parts[1]) or {}
        body = parts[2].strip()
        return fm, body
    except yaml.YAMLError:
        return {}, content


def find_job_application_notes() -> List[Path]:
    """Find all markdown files with job-application tag."""
    job_notes = []
    seen = set()
    
    # Search in common locations
    search_dirs = [
        VAULT_ROOT / "jobs",
        VAULT_ROOT / "projects",
        VAULT_ROOT / "daily",
        VAULT_ROOT / "fleeting",
        VAULT_ROOT / "parking-lot",
        VAULT_ROOT,  # root level
    ]
    
    for search_dir in search_dirs:
        if not search_dir.exists():
            continue
        for md_file in search_dir.rglob("*.md"):
            # Deduplicate by resolved path
            try:
                resolved = md_file.resolve()
                if resolved in seen:
                    continue
                seen.add(resolved)
            except Exception:
                pass
            
            # Quick tag check before parsing
            try:
                content = md_file.read_text(encoding="utf-8")
                if "job-application" in content.lower() or "job_application" in content.lower():
                    job_notes.append(md_file)
            except Exception:
                pass
    
    return job_notes


def get_stale_applications() -> List[Dict]:
    """Scan job application notes for stale applications needing follow-up."""
    stale_apps = []
    job_notes = find_job_application_notes()
    
    for note_path in job_notes:
        try:
            content = note_path.read_text(encoding="utf-8")
        except Exception:
            continue
        
        props, _ = parse_frontmatter(content)
        
        # Check if it's a job application note
        tags = props.get("tags", [])
        if isinstance(tags, str):
            tags = [tags]
        tag_str = " ".join(str(t).lower() for t in tags)
        if "job-application" not in tag_str and "job_application" not in tag_str:
            continue
        
        status = props.get("status", "")
        applied_date = props.get("applied_date", "")
        last_contact = props.get("last_contact", applied_date)
        
        if status != "Applied":
            continue
        
        # Calculate days since last contact
        try:
            contact_date = datetime.fromisoformat(str(last_contact)).date()
            days_since = (datetime.now().date() - contact_date).days
        except (ValueError, TypeError):
            days_since = 999
        
        if days_since >= 7:
            stale_apps.append({
                "file": str(note_path.relative_to(VAULT_ROOT)),
                "company": props.get("company", "Unknown Company"),
                "role": props.get("role", "Unknown Role"),
                "hiring_manager": props.get("hiring_manager", ""),
                "alumni_contact": props.get("alumni_contact", ""),
                "job_url": props.get("job_url", ""),
                "jd_summary": props.get("jd_summary", ""),
                "cover_letter_hook": props.get("cover_letter_hook", ""),
                "follow_up_count": int(props.get("follow_up_count", 0)),
                "next_action": props.get("next_action", ""),
                "priority": props.get("priority", "Medium"),
                "days_since_contact": days_since,
                "applied_date": str(applied_date) if applied_date else "",
                "last_contact": str(last_contact) if last_contact else "",
            })
    
    return stale_apps


def generate_followup_email(app: Dict) -> str:
    """Generate follow-up email draft."""
    company = app["company"]
    role = app["role"]
    hiring_manager = app["hiring_manager"]
    hook = app["cover_letter_hook"]
    follow_up_num = app["follow_up_count"] + 1
    days = app["days_since_contact"]
    
    greeting = f"Hi {hiring_manager}," if hiring_manager else "Hi there,"
    
    if follow_up_num == 1:
        subject = f"Following up: {role} application at {company}"
        body = f"""{greeting}

I applied for the {role} position at {company} on {app['applied_date']} and wanted to follow up on my application.

{hook}

I'm genuinely excited about the opportunity to contribute to {company}'s mission and would love to discuss how my background in full-stack development (Python/FastAPI, React/Next.js, Node.js) and AI/ML engineering (LangChain, FAISS, RAG systems) aligns with your team's needs.

I've recently shipped a Chrome extension for ATS resume optimization and built a RAG-powered second brain on Hugging Face Spaces — both demonstrating the kind of end-to-end product thinking I'd bring to this role.

Would you be open to a brief conversation? I'm flexible with timing and can work around your schedule.

Best regards,
Aashutosh Kumar Bhardwaj
Final-year B.Tech | ABESIT Ghaziabad
GitHub: github.com/aashutoshkumarbhardwaj
Portfolio: aashutoshkumarbhardwaj.xyz
LinkedIn: linkedin.com/in/aashutoshkumarbhardwaj"""
    else:
        subject = f"Checking in: {role} application at {company} (Follow-up #{follow_up_num})"
        body = f"""{greeting}

Following up on my previous note from {app['last_contact']} regarding the {role} position.

I know hiring processes can take time, and I wanted to reiterate my strong interest in joining {company}. Since we last connected, I've continued building — most recently completing the Chrome extension ATS optimizer and advancing the RAG pipeline for my second brain project.

If there's any additional information I can provide or if the timeline has shifted, please let me know. I'm happy to share code samples, project demos, or references at your convenience.

Thank you for your time and consideration.

Best regards,
Aashutosh Kumar Bhardwaj
Final-year B.Tech | ABESIT Ghaziabad
GitHub: github.com/aashutoshkumarbhardwaj
Portfolio: aashutoshkumarbhardwaj.xyz
LinkedIn: linkedin.com/in/aashutoshkumarbhardwaj"""
    
    return f"""---
title: "Follow-up Email - {company} - {role}"
date: {datetime.now().date().isoformat()}
tags:
  - job-followup
  - draft
  - email
company: "{company}"
role: "{role}"
followup_number: {follow_up_num}
days_since_contact: {days}
priority: "{app['priority']}"
---

# {subject}

{body}

---

## Metadata
- **Application File:** `{app['file']}`
- **Job URL:** {app['job_url'] or 'N/A'}
- **Hiring Manager:** {hiring_manager or 'Not identified'}
- **Alumni Contact:** {app['alumni_contact'] or 'None'}
- **Original Hook:** {hook or 'Not captured'}
- **Next Action:** {app['next_action'] or 'Send this follow-up'}
"""


def generate_linkedin_connect(app: Dict) -> str:
    """Generate LinkedIn connection request draft."""
    company = app["company"]
    role = app["role"]
    hiring_manager = app["hiring_manager"]
    alumni = app["alumni_contact"]
    
    if hiring_manager:
        note = f"Hi {hiring_manager}, I'm a final-year B.Tech student (ABESIT) who applied for the {role} role at {company}. I've been following {company}'s work in {{tech_stack}} and built similar systems (RAG pipelines, Chrome extensions, full-stack apps). Would value connecting — even if just to stay in touch for future opportunities. Thanks!"
    elif alumni:
        note = f"Hi {alumni}, fellow ABESIT grad here! I applied for the {role} role at {company} and noticed your profile. Would love to connect and hear about your experience at {company}. Currently building AI/ML engineering portfolio (RAG, Chrome extensions, full-stack). Grateful for any insight!"
    else:
        note = f"Hi, I'm a final-year B.Tech student who applied for the {role} role at {company}. I've built production-grade systems in Python/FastAPI/React and AI/ML (LangChain, FAISS, RAG). Would value connecting with the {company} team to stay on your radar for current/future opportunities. Thanks!"
    
    return f"""---
title: "LinkedIn Connect - {company} - {role}"
date: {datetime.now().date().isoformat()}
tags:
  - job-followup
  - draft
  - linkedin
company: "{company}"
role: "{role}"
target: "{hiring_manager or alumni or 'Hiring Team'}"
type: "connection_request"
---

# LinkedIn Connection Request (300 char limit)

{note}

---

## Metadata
- **Application File:** `{app['file']}`
- **Character Count:** {len(note)}
- **Target:** {hiring_manager or alumni or 'General hiring team'}
- **Alumni:** {'Yes' if alumni else 'No'}
"""


def generate_referral_ask(app: Dict) -> str:
    """Generate referral request draft if alumni contact exists."""
    if not app["alumni_contact"]:
        return ""
    
    company = app["company"]
    role = app["role"]
    alumni = app["alumni_contact"]
    hook = app["cover_letter_hook"]
    
    note = f"""Hi {alumni},

Hope you're doing well! Fellow ABESIT grad here (batch of 2027). I applied for the {role} position at {company} and saw you're on the team — would be incredibly grateful for a referral or even just a quick chat about the role/team culture.

A bit about me: final-year B.Tech, building full-stack + AI/ML systems. Recent projects:
- Chrome extension for ATS resume optimization (LinkedIn auto-fill, 99% accuracy target)
- RAG-powered second brain on Hugging Face Spaces (FastAPI + FAISS + LangChain + Gradio)
- DSA: 150+ problems across LeetCode/Codeforces/CodeChef (Two Pointers, Sliding Window, DP patterns)

{hook}

No pressure at all — just thought I'd reach out to a fellow ABESITian. Happy to share my resume/portfolio if helpful.

Thanks for your time!
Aashutosh"""
    
    return f"""---
title: "Referral Ask - {company} - {role}"
date: {datetime.now().date().isoformat()}
tags:
  - job-followup
  - draft
  - referral
company: "{company}"
role: "{role}"
alumni: "{alumni}"
---

# Referral Request (LinkedIn Message / Email)

{note}

---

## Metadata
- **Application File:** `{app['file']}`
- **Alumni Contact:** {alumni}
- **Original Hook:** {hook or 'Not captured'}
"""


def write_drafts(app: Dict, drafts_dir: Path) -> List[Path]:
    """Write all draft files for an application."""
    company = app["company"].replace(" ", "_").replace("/", "_")
    role = app["role"].replace(" ", "_").replace("/", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    base_name = f"followup_{company}_{role}_{timestamp}"
    
    written = []
    
    # Email follow-up
    email_path = drafts_dir / f"{base_name}_email.md"
    email_path.write_text(generate_followup_email(app))
    written.append(email_path)
    
    # LinkedIn connect
    li_path = drafts_dir / f"{base_name}_linkedin.md"
    li_path.write_text(generate_linkedin_connect(app))
    written.append(li_path)
    
    # Referral ask (if alumni)
    if app["alumni_contact"]:
        ref_path = drafts_dir / f"{base_name}_referral.md"
        ref_path.write_text(generate_referral_ask(app))
        written.append(ref_path)
    
    return written


def main():
    print(f"🤖 Job Follow-Up Engine — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)
    
    # Ensure fleeting directory exists
    FLEETING_DIR.mkdir(parents=True, exist_ok=True)
    
    # Get stale applications
    stale_apps = get_stale_applications()
    
    if not stale_apps:
        print("✅ No stale applications found (all contacted within 7 days)")
        return
    
    print(f"📬 Found {len(stale_apps)} stale application(s) needing follow-up:")
    for app in stale_apps:
        print(f"  • {app['company']} — {app['role']} ({app['days_since_contact']} days since contact)")
    
    # Generate drafts
    all_drafts = []
    for app in stale_apps:
        drafts = write_drafts(app, FLEETING_DIR)
        all_drafts.extend(drafts)
        print(f"  ✍️  Created {len(drafts)} draft(s) for {app['company']} - {app['role']}")
    
    # Summary
    print("\n" + "=" * 60)
    print(f"📁 Total drafts created: {len(all_drafts)}")
    print(f"📂 Location: {FLEETING_DIR}")
    print("\nNext steps:")
    print("  1. Open fleeting/ folder in Obsidian")
    print("  2. Review each draft, personalize as needed")
    print("  3. Send email/LinkedIn message")
    print("  4. Update application note: increment follow_up_count, set last_contact=today, add next_action")
    print("\n🎯 Follow-up engine complete.")


if __name__ == "__main__":
    main()