---
title: "{{title}}"
subtitle: "{{subtitle}}"
tags: [content-draft, {{platform}}, {{content_type}}]
cssclasses: [content-draft]
date: {{date}}
platform: {{platform}}  # substack | medium
status: draft  # draft | reviewing | published
---

# {{title}}

> [!abstract|tldr] **TL;DR / Hook**
> {{hook}}

---

## 🎯 Platform: {{platform}}

> [!note|sticky-note sticky-{{platform_color}}]
> **{{platform}} Voice Notes:**
> {{voice_notes}}

---

## 📝 Raw Notes / Bullets (Your Input)

{{raw_notes}}

---

## ✍️ Draft — {{platform}} Version

> [!note|card-paper handwritten]
> ### Working Title Options
> 1. ` `
> 2. ` `
> 3. ` `

---

### {{platform}} Structure

{{#if platform=="substack"}}
#### 📧 Newsletter Format
> **TL;DR** — ` `
> 
> ---
> 
> ## The Problem
> ` `
> 
> ---
> 
> ## The Insight
> ` `
> 
> ```code
> ` `
> ```
> 
> ---
> 
> ## Do This Today
> 1. ` `
> 2. ` `
> 3. ` `
> 
> ---
> 
> ## One Thing to Remember
> > ` `
> 
> ---
> 
> ## P.S.
> ` `
{{/if}}

{{#if platform=="medium"}}
#### 📰 Article Format
> **Subtitle** — ` `
> 
> ---
> 
> ### The Hook
> ` `
> 
> ---
> 
> ### The Core Idea
> ` `
> 
> ```code
> ` `
> ```
> 
> ---
> 
> ### 3 Things You Can Use Right Now
> | # | Action | Time | Impact |
> |---|--------|------|--------|
> | 1 | ` ` | ` ` | ` ` |
> | 2 | ` ` | ` ` | ` ` |
> | 3 | ` ` | ` ` | ` ` |
> 
> ---
> 
> ### What I Got Wrong
> ` `
> 
> ---
> 
> ### Final Thought
> > ` `
> 
> ---
> 
> **CTA**: Clap 👏 + Follow for more → [Substack Link]
{{/if}}

---

## ✅ Pre-Publish Checklist

> [!todo|card]
> - [ ] Headline passes "would I click?" test
> [ ] Opening hooks in < 3 seconds
> [ ] Scannable (subheads, bullets, code blocks)
> [ ] One memorable quote / framework / visual
> [ ] CTA clear and low-friction
> [ ] Tags / topics set
> [ ] Cross-link to other piece added
> [ ] Scheduled / published

---

## 📊 Post-Publish Metrics (Fill After)

| Metric | Substack | Medium |
|--------|:--------:|:------:|
| Opens / Views | ` ` | ` ` |
| Click-through / Read Ratio | ` ` | ` ` |
| Subscribes / Follows | ` ` | ` ` |
| Comments / Responses | ` ` | ` ` |
| Shares / Reposts | ` ` | ` ` |

---

> [!note|sticky-note sticky-purple sticky-taped]
> ### 🔄 Repurpose Ideas
> - Thread version for X/Twitter
> - Carousel for LinkedIn
> - Short for Instagram Reels / Shorts
> - Discussion starter for Discord/Reddit