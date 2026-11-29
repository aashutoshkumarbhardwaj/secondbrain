---
cssclasses: [home-page, aether-ui]
tags: [home, command-center, dashboard]
---

<div class="home-header">
  <div class="home-header-content">
    <h1>⟡ COMMAND CENTER</h1>
    <p class="subtitle">Single source of truth. Everything connected. Everything flowing.</p>
    <div class="meta">
      <span>📅 {{date:dddd, MMMM D, YYYY}}</span>
      <span>📊 Week {{date:W}}</span>
      <span>⏰ {{time:HH:mm}}</span>
      <span>🎯 <span class="data-flow-indicator">Synced</span></span>
    </div>
  </div>
</div>

---

## 🌅 Today's Execution Flow

> [!abstract|card] **MORNING STARTUP (9:00 AM)**
> ```mermaid
> flowchart TD
>     A[🌅 Wake 6:30] --> B[💧 Hydrate + ☕ Coffee]
>     B --> C[📋 Open Daily Note<br/>Mod+Shift+d]
>     C --> D[🎯 Set 3 Intentions]
>     D --> E[🧠 DSA Triad<br/>LC + CF + CC]
>     E --> F[🏗️ Build Lane #1<br/>90 min deep work]
>     F --> G[🏗️ Build Lane #2<br/>90 min deep work]
>     G --> H[📤 Push → TickTick<br/>python ticktick_sync.py push]
>     style A fill:#1a1d24,stroke:#5c6eff,stroke-width:2px
>     style H fill:#22c55e22,stroke:#22c55e,stroke-width:2px
> ```
>
> **Priority Stack (in order):**
> - [ ] **DSA Triad** — 1 LC + 1 CF + 1 CC
> - [ ] **Build Lane #1** — Chrome Extension: Fix LinkedIn dropdown selectors + verify-after-fill
> - [ ] **Build Lane #2** — Second Brain HF Space: Deploy + test embeddings
> - [ ] **20+ Job Apps** — RAGnitionai, Oriel Financial, Hirist batch
> - [ ] **Content** — heyasu Reel 6 PM + Inayatay 9 PM + 3 Tweets
> - [ ] **Health** — Workout 45 min + Minoxidil 2× + Skincare AM/PM
> - [ ] **Reading** — 3 atomic bullets to Spine
>
> <span class="data-flow-indicator">🔄 Synced: TickTick ←→ Obsidian ←→ GitHub</span>

---

## 📊 Live Scorecard

> [!tip|card] **Today's Metrics**
> | Metric | Target | Actual | Status |
> |--------|--------|--------|--------|
> | DSA Triad | 3 | 0 | ⏳ Pending |
> | Build Lane #1 | Done | 0% | ⏳ Pending |
> | Build Lane #2 | Done | 0% | ⏳ Pending |
> | Job Applications | 20+ | 0 | ⏳ Pending |
> | Content Posts | 4 | 0 | ⏳ Pending |
> | Reading Bullets | 3 | 0 | ⏳ Pending |
> | Workout | 45 min | — | ⏳ Pending |
> | Minoxidil | 2× | — | ⏳ Pending |
> | Skincare | AM+PM | — | ⏳ Pending |
> | Sleep by 23:30 | Yes | — | ⏳ Pending |
>
> **Daily Score: — / 10** — `Not scored yet`
>
> <span class="data-flow-indicator">🔄 Auto-updates from TickTick pull at 3:30 PM & 9:00 PM</span>

---

## 🎯 Active Build Lanes

> [!abstract|card card-sketched] **Lane 1: ATS Resume Optimizer Chrome Extension**
> - **Status:** 🟡 Partial — LinkedIn automation working/not working
> - **Stack:** MV3, Vite, TypeScript, Shadow DOM handling
> - **Today's Focus:** Fix dropdown/select handling + multi-step flow verification
> - **Blockers:** Dynamic form detection, anti-bot measures
> - **Next Commit:** `fix: linkedin dropdown selectors + verify-after-fill`
> - **Progress:**
>   - [x] MV3 scaffold + background script
>   - [x] Content script injection
>   - [ ] LinkedIn adapter v1 (dropdowns)
>   - [ ] Verify-after-fill pattern
>   - [ ] Training flywheel (correction capture)
>
> <span class="data-flow-indicator">🔗 [[projects/ats-resume-optimizer|Project Note]]</span>

> [!success|card card-paper] **Lane 2: Second Brain HF Space**
> - **Status:** ⏳ Not started
> - **Stack:** FastAPI, FAISS, LangChain, HuggingFace Spaces
> - **Today's Focus:** Deploy embeddings + test semantic search
> - **Blockers:** GPU quota, cold start latency
> - **Next Commit:** `feat: deploy semantic search + test queries`
> - **Progress:**
>   - [x] Local FAISS index working
>   - [ ] HF Space config
>   - [ ] Embeddings API
>   - [ ] Search UI
>
> <span class="data-flow-indicator">🔗 [[projects/second-brain-hf|Project Note]]</span>

---

## 📬 Interview Pipeline & Placement

> [!warning|card] **Critical (This Week)**
> - **OakNorth** (via Ashby) — Application received, reviewing → *Track 7 days*
> - **UST** — Application successful → *Track 14 days*
> - **CAL Bangladesh** — AI Engineer, Sharjah → *Clarify remote/onsite*
> - **ABESIT Placement Cell** — GenAI Mock Interview tools → **DO TODAY**
>
> <span class="data-flow-indicator">🔗 Logged in [[jarvis_brain|Job Tracker]]</span>

> [!tip|card] **Priority Applications (Tomorrow 9 AM Batch)**
> 1. **RAGnitionai** — Software Engineer, Pune 🎯 *Local + AI/RAG stack*
> 2. **Oriel Financial** — Full Stack, Gurgaon 🎯 *Cluster apply*
> 3. **Hirist.tech** — 10+ curated roles 🎯 *Review all*
> 4. **Glassdoor** — 12 Full Stack roles, Gurgaon 🎯 *Batch apply*
> 5. **Google Alerts** — ML/Applied AI roles 🎯 *Filter & apply*

---

## 🧠 Quick Capture & Navigation

> [!example|card] **Create Now**
> - `Mod+Alt+t` → Insert Template
> - `Mod+Shift+d` → Today's Daily Note
> - `Mod+o` → Quick Switcher
> - `Mod+g` → Graph View
>
> <span class="data-flow-indicator">🔄 All notes sync → GitHub → Tablet via Termux</span>

> [!abstract|card card-sketched] **Essential Links**
> - [[Home|🏠 Command Center]] — This page
> - [[daily/|📂 All Daily Notes]] — Chronological journal
> - [[templates/daily-note.md|📋 Daily Template]] — Fresh note from template
> - [[templates/project-note.md|🏗️ Project Template]] — New build lane
> - [[templates/reading-note.md|📚 Reading Template]] — Atomic notes
> - [[roadmap.md|🗺️ Roadmap]] — 6-month view
> - [[lanes.md|🛤️ Lanes]] — Current build lanes
> - [[spine.md|🧬 Spine]] — Knowledge backbone
> - [[daily/2026-11-29.md|📅 Today's Note]] — Working document
> - [[goals/monthly/2026-12|🎯 Monthly Goal (Dec 2026)]] — North star
> - [[goals/weekly/2026-W48|📅 This Week (W48)]] — Sprint plan
> - [[learning/dsa/two-pointers-plan|🧠 Two Pointers Mastery]] — DSA pattern
> - [[learning/roadmap/ai-engineer|🤖 AI Engineer Roadmap]] — Learning track
> - [[learning/books/back-of-napkin|📖 Back of Napkin]] — Visual thinking

---

## ⚙️ System Health & Sync

> [!success|card] **GitHub Sync**
> - **Repo:** `aashutoshkumarbhardwaj/secondbrain`
> - **Branch:** `main` • `obsidian-vault/` subtree
> - **Auto-sync:** `git add -A && commit → pull --rebase → push → tablet pull`
> - **Last Sync:** Check `./sync-to-github.sh` output
> - **Tablet:** `/mnt/sdcard/obsidian-vault` auto-pull on push
>
> <span class="data-flow-indicator">🔄 Cron: 9 AM push • 3:30 PM pull • 9 PM pull • Sun 10 AM review</span>

> [!tip|card card-sketched] **TickTick Integration**
> - **Lists:** Today • Parking Lot • Weekly Review • Inbox
> - **Push:** Unchecked `[ ]` from daily note → TickTick
> - **Pull:** Completed `status==2` → Obsidian `[x]` → GitHub sync
> - **Telegram:** "add task X" / "done Y" / "list tasks" → instant sync
> - **Last Pull:** 3:30 PM & 9:00 PM daily
>
> <span class="data-flow-indicator">🔄 Token valid ~180 days (OAuth)</span>

---

## 📈 Weekly View

> [!abstract|card] **This Week (Week {{date:W}})**
> | Day | DSA | Build | Jobs | Content | Health | Score |
> |-----|-----|-------|------|---------|--------|-------|
> | Mon | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | — |
> | Tue | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | — |
> | Wed | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | — |
> | Thu | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | — |
> | Fri | ✅ | 🟡 | ✅ | 🟡 | ❌ | 5.5 |
> | **Sat** | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | **?** |
> | Sun | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | — |
>
> **Weekly Loop (Sun 10 AM):** Review scores → Adjust lanes → Plan week → Archive

---

## 🎨 Quick Actions

> [!success|card] **One-Click Commands**
> - **Push tasks:** `python3 /root/secondbrain/ticktick_sync.py push`
> - **Pull & sync:** `python3 /root/secondbrain/ticktick_sync.py pull`
> - **Full GitHub:** `cd /root/secondbrain && ./obsidian-vault/sync-to-github.sh`
> - **List TickTick:** `python3 /root/secondbrain/ticktick_sync.py lists`
> - **Job log:** `python3 /root/.hermes/jarvis_brain.py job "Company" "Role" "Applied"`

---

> [!note|sticky-note sticky-purple sticky-taped]
> ### ✨ Quick Capture
> *Drop a fleeting thought here — it'll become a proper note later*

---

*Command Center v2.0 • Beautiful, connected, alive.*  
*Last updated: {{date:YYYY-MM-DD HH:mm}} • Aether UI • `templates/home-dashboard.md`*
<!-- Test sync: Sun Nov 29 21:16:03 UTC 2026 -->
