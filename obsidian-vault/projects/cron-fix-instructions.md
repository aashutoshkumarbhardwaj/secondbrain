---
cssclasses: project-note
tags: [fix, cron, troubleshooting]
---

# 🔧 Cron Jobs Fix — What's Broken & How to Fix

## 🚨 Current Issues

| Job | Error | Root Cause |
|-----|-------|------------|
| **All Telegram Reminders** | `Telegram send failed: httpx.ConnectError` | Endpoint returns 404 — proxy dead |
| **Life Check** | `models/auto is not found` | Model set to `auto` (invalid) |
| **Message Delivery** | HTTP 404 from `tg-proxy.ashutoshkumarbhardwaj7.workers.dev` | Worker service not deployed/removed |

---

## 🔧 How to Fix

### Option 1: Fix Telegram (Requires your token)
1. **Get your bot token:** `@userinfobot` on Telegram
2. **Edit config.yaml:**
```yaml
providers:
  telegram:
    base_url: https://api.telegram.org/bot<YOUR_TOKEN>
```

### Option 2: Use Email Delivery Instead
Change delivery target:
```yaml
deliver: "local"  # Saves to ~/.hermes/cron/output/
```

### Option 3: Fix Model Settings
Update default model in config:
```yaml
model:
  provider: anthropic
  default: claude-sonnet-4
```

---

## ✅ Current Working Setup

| Job | Status | Delivery |
|-----|--------|----------|
| **Auto-sync** | ✅ OK | Local (GitHub sync) |
| **Job Follow-Up** | ⚠️ Broken | Need Telegram fix |
| **Day/Night Reminders** | ⚠️ Broken | Need Telegram fix |
| **Life Check** | ⚠️ Broken | Model config issue |

---

## 📋 Action Items

**You need to:**
1. Get Telegram bot token from `@userinfobot`
2. Update config or disable reminders until fixed
3. Choose: Telegram delivery vs local file storage

Or I can **disable all reminder cron jobs** until you can fix the Telegram endpoint.