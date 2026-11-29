# Content Pipeline — Substack + Medium (2-3x/week)

## Handoff Flow
1. **You drop raw notes/bullets** in Telegram (or Obsidian `fleeting/`)
2. **I write both versions** → save to:
   - `/content/substack/YYYY-MM-DD-slug.md`
   - `/content/medium/YYYY-MM-DD-slug.md`
3. **You review → publish manually** (Substack: copy-paste; Medium: copy-paste or API if you enable later)

---

## Platform Voice Cheatsheet

| Element | Substack (Newsletter) | Medium (Public Article) |
|---------|----------------------|------------------------|
| **Headline** | Personal, curiosity-gap | SEO-friendly, promise-driven |
| **Opening** | "Here's what I'm seeing..." | Story + vulnerability hook |
| **Structure** | TL;DR → Problem → Insight → Action → P.S. | Hook → Core Idea (scannable) → 3 Actions → Reflection → CTA |
| **Code** | Minimal, illustrative | Full snippets, syntax-highlighted |
| **CTA** | "Reply / subscribe" | "Clap + follow + newsletter link" |
| **Length** | 800-1500 words | 1200-2500 words |
| **Frequency** | 2-3x/week | Same pieces, cross-posted |

---

## Content Types (1 & 2)

### Type 1: Technical/AI Engineering Deep-Dives
- **Substack**: "How I built X in 48 hrs with Y" + code + lesson
- **Medium**: Same + "Here's the repo, here's the deploy, here's what broke"

### Type 2: Career/Job-Search Reality Checks
- **Substack**: "Applied to 200 roles — here's what actually got replies"
- **Medium**: "The unspoken rules of 2025 SDE hiring" + template + data

---

## Quick Commands

```bash
# Create new piece from template (run from vault root)
cp content/substack/_TEMPLATE.md content/substack/$(date +%F)-slug.md
cp content/medium/_TEMPLATE.md content/medium/$(date +%F)-slug.md

# List drafts
ls content/substack/*.md | grep -v _TEMPLATE
ls content/medium/*.md | grep -v _TEMPLATE
```

---

## Idea Parking Lot (drop raw bullets here anytime)
- 
- 
-