#!/usr/bin/env python3
from notion_client import NotionClient
from datetime import datetime

client = NotionClient()
today = datetime.now().strftime("%Y-%m-%d")

# Page IDs
daily_id = "43171e5e-8824-815a-ba65-f73f8b3a1105"
weekly_id = "43171e5e-8824-8114-ae01-f035a526fc38"
monthly_id = "43171e5e-8824-818e-8e6f-ecd7d0489f45"

# Helper to build blocks - using static methods from NotionClient
h = lambda t, l=1: {"object": "block", "type": f"heading_{l}", f"heading_{l}": {"rich_text": [{"text": {"content": t}}]}}
p = lambda t: {"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"text": {"content": t}}]}}
d = lambda: {"object": "block", "type": "divider", "divider": {}}
td = lambda t: {"object": "block", "type": "to_do", "to_do": {"rich_text": [{"text": {"content": t}}], "checked": False}}

# 1. DAILY CHECKLIST CONTENT
daily_blocks = [
    h(f"📅 DAILY CHECKLIST - {today}", 1),
    d(),
    h("🎯 TODAY'S GOALS", 2),
    td("Job Applications: 20+ targets"),
    td("Build Work: 2 hours Build Lane #1 (ATS Extension)"),
    td("DSA: 1 LeetCode + 1 codeforces + 1 codechef"),
    td("Content: Journal synthesis"),
    td("Read: 1 chapter Back of the Napkin"),
    d(),
    h("💪 HEALTH TRACKING", 2),
    td("Workout: 45 min (AM schedule)"),
    td("Water: 2L+"),
    td("Minoxidil: Morning dose"),
    td("Minoxidil: Evening dose"),
    td("Skincare: AM routine"),
    td("Skincare: PM routine"),
    td("Sleep: By 11:30 PM"),
    d(),
    h("📊 PROGRESS TRACK", 2),
    td("Review yesterday's goals completed"),
    td("Plan today's priorities"),
    d(),
    h("📝 DAILY REFLECTION", 2),
    p("Morning win:"),
    p("Energy level:"),
    p("Key accomplishment:")
]

# 2. WEEKLY PLANNING CONTENT
weekly_blocks = [
    h("📆 WEEKLY PLANNING", 1),
    p(f"Week of {today}"),
    d(),
    h("🎯 WEEKLY GOALS", 2),
    td("Job Applications: 140+ (20+/day)"),
    td("Build Work: 10+ hours (ATS Extension launch)"),
    td("DSA: 15 problems (Two Pointers/Sliding Window)"),
    td("Learning: 3 chapters Back of the Napkin"),
    d(),
    h("📅 DAILY BREAKDOWN", 2),
    td("Mon: 20 apps + 3 DSA + 2h build"),
    td("Tue: 20 apps + 3 DSA + 2h build"),
    td("Wed: 20 apps + 3 DSA + 2h build"),
    td("Thu: 20 apps + 3 DSA + 2h build"),
    td("Fri: 20 apps + 3 DSA + 2h build"),
    td("Sat: Buffer day - review + catchup"),
    td("Sun: Review week + plan next"),
    d(),
    h("💪 HEALTH TRACKING", 2),
    td("Workout: 5-6 sessions"),
    td("Minoxidil: 14 doses (AM+PM)"),
    d(),
    h("🔄 FRIDAY REVIEW", 2),
    td("Applications this week: ___/140"),
    td("DSA problems: ___/15"),
    td("Build hours: ___/10"),
    td("Health targets met: 5/5"),
    td("Lessons learned"),
    td("Goals for next week")
]

# 3. MONTHLY GOALS CONTENT
monthly_blocks = [
    h("📅 MONTHLY GOALS", 1),
    p(f"Month: {today[:7]}"),
    d(),
    h("🎯 MONTHLY TARGETS", 2),
    td("Job Applications: 800+ (20+/day)"),
    td("Build Work: 40+ hours (ATS Extension shipping)"),
    td("DSA: 60 problems (4 weeks × 15)"),
    td("Learning: 12 chapters Back of the Napkin"),
    d(),
    h("📊 WEEKLY TRACKER", 2),
    td("Week 1: Applications ___/140"),
    td("Week 2: Applications ___/140"),
    td("Week 3: Applications ___/140"),
    td("Week 4: Applications ___/140"),
    d(),
    h("💪 HEALTH MILESTONES", 2),
    td("Minoxidil streak: 60+ days"),
    td("Workout: 24+ sessions"),
    td("Sleep: 7-8 hours nightly"),
    d(),
    h("📚 LEARNING PATHWAY", 2),
    td("System Design: Complete Back of the Napkin"),
    td("ML Theory: CS224n lectures"),
    td("DSA: Two Pointers + Sliding Window mastery"),
    d(),
    h("🔄 MONTHLY REVIEW", 2),
    td("Applications completed: ___/800"),
    td("DSA problems: ___/60"),
    td("Build hours: ___/40"),
    td("Key wins this month"),
    td("Challenges faced"),
    td("Focus areas for next month")
]

# Append all blocks
print("Updating DAILY page...")
client.append_blocks(daily_id, daily_blocks)
print("✅ Daily page updated")

print("Updating WEEKLY page...")
client.append_blocks(weekly_id, weekly_blocks)
print("✅ Weekly page updated")

print("Updating MONTHLY page...")
client.append_blocks(monthly_id, monthly_blocks)
print("✅ Monthly page updated")

print("\n🎉 All three templates are fully populated!")