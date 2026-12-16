#!/usr/bin/env python3
"""
AI Engineer: Competitive Analysis Framework
Compare your progress against top performers in your target domain
"""

import yaml
from pathlib import Path
from dataclasses import dataclass
from typing import List

VAULT_ROOT = Path("/root/secondbrain/obsidian-vault")

def generate_competitive_analysis_template(person_name: str, profile_link: str, 
                                           current_role: str, company: str) -> str:
    skills_list = ["Python", "FastAPI", "LangChain", "FAISS", "Gradio", "React", "Next.js", "TypeScript", "AWS/AI-ML"]
    skills_lines = "\n".join(f"- {skill}" for skill in skills_list)
    
    return f"""---
title: "Competitive Analysis — {person_name}"
date: 2026-11-29
tags:
  - competitive-analysis
  - research
  - career-insight
profile_link: "{profile_link}"
current_role: "{current_role}"
---

# Competitive Analysis: {person_name}

## 🔍 PROFILE SNAPSHOT
- **Current Role:** {current_role}
- **Company:** {company}
- **Profile:** {profile_link}

## 🎯 KEY SKILLS (Tech Stack)
{skills_lines}

## 🏆 ACHIEVEMENTS & IMPACT
- 
- 

## ⚔️ WHAT THEY DO BETTER

### 1. **Product Thinking**
> 

### 2. **Technical Execution**
> 

### 3. **Career Velocity**
> 

## 📚 WHAT YOU CAN LEARN

### Immediate Actions (This Week)
- [ ] 
- [ ] 
- [ ] 

### Medium-term Gap (This Month)
- [ ] 

### Long-term Parallel (Next 3 Months)
- [ ] 

## 🛠️ ACTION PLAN FOR SHREY SINGH

1. **Research Deep Dive** - Use Firecrawl to scrape recent posts/projects
2. **Skill Mapping** - Compare against your DSA + stack mastery
3. **Gap Identification** - Highlight missing experience/degree
4. **Parallel Path** - Build similar projects, get cited as inspiration
5. **Connection Strategy** - Value-first outreach (not "mentor me")

---

## 🔗 RELATED NOTES
- [[learning/roadmap/ai-engineer]]
- [[jobs.base]]
- [[projects/chrome-extension-ats]]
- [[projects/rag-second-brain]]
"""

def main():
    # Pre-filled template for Shrey Singh
    template = generate_competitive_analysis_template(
        person_name="Shrey Singh",
        profile_link="https://www.linkedin.com/in/shrey-singh7",
        current_role="Software Engineer",
        company="Unknown"
    )
    print(template)

if __name__ == "__main__":
    main()