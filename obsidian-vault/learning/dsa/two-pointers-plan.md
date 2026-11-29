---
cssclasses: learning-page, clean-ui
tags: [learning, dsa, two-pointers, sliding-window]
---

# ⟡ Two Pointers / Sliding Window — Mastery Plan
> **Goal:** Internalize 15 core patterns, solve 30 problems, recognize instantly in interviews
> <span class="date-badge">📅 Week 48 (Nov 30 - Dec 6)</span>

---

> [!multi-column] **🎯 PATTERN MAP**
>> [!abstract]+ **Core Two Pointers Patterns**
>> | # | Pattern | Key Insight | Canonical Problems |
>> |---|---------|-------------|-------------------|
>> | 1 | **Opposite Ends → Center** | Sorted array, sum/target | LC 167, 11, 15, 42 |
>> | 2 | **Fast/Slow Pointers** | Cycle detection, middle | LC 141, 142, 876, 234 |
>> | 3 | **Same Direction (Sliding Window)** | Subarray/substring constraints | LC 3, 76, 209, 438, 904 |
>> | 4 | **Partition / Dutch Flag** | In-place rearrangement | LC 75, 283, 912 |
>> | 5 | **Merge / Intersection** | Two sorted sequences | LC 88, 21, 23 |
>>
>> [!tip]+ **Sliding Window Sub-patterns**
>> | # | Sub-pattern | When to Use | Template |
>> |---|-------------|-------------|----------|
>> | 1 | **Fixed Size** | `k`-length subarray | `for i in range(k, n): window += arr[i] - arr[i-k]` |
>> | 2 | **Variable — Expand/Contract** | At most/at least `K` distinct | `while valid: shrink; while !valid: expand` |
>> | 3 | **Minimum Window** | Shortest valid substring | Track `best = inf`, update on valid |
>> | 4 | **Maximum Window** | Longest valid subarray | Track `best = 0`, update on valid |

---

> [!multi-column] **📚 DAILY PROBLEM SET (Week 48)**
>> [!example]+ **Mon Nov 30 / Dec 1 — Opposite Ends (Review + Warmup)**
>> - [ ] LC 167 — Two Sum II (Easy) — *Done today*
>> - [ ] LC 11 — Container With Most Water (Medium)
>> - [ ] LC 15 — 3Sum (Medium) — *sort + two pointers*
>> - [ ] LC 42 — Trapping Rain Water (Hard) — *two pointers O(1) space*
>>
>> [!success]+ **Tue Dec 2 — Fast/Slow + Cycle Detection**
>> - [ ] LC 141 — Linked List Cycle (Easy)
>> - [ ] LC 142 — Linked List Cycle II (Medium)
>> - [ ] LC 876 — Middle of Linked List (Easy)
>> - [ ] LC 234 — Palindrome Linked List (Easy) — *reverse half*
>>
>> [!abstract]+ **Wed Dec 3 — Sliding Window: Fixed + Variable**
>> - [ ] LC 76 — Minimum Window Substring (Hard) — *template master*
>> - [ ] LC 209 — Minimum Size Subarray Sum (Medium)
>> - [ ] LC 438 — Find All Anagrams (Medium) — *fixed window + count match*
>> - [ ] LC 904 — Fruit Into Baskets (Medium) — *at most 2 distinct*
>>
>> [!tip]+ **Thu Dec 4 — Variable Window: At Most / Exactly K**
>> - [ ] LC 992 — Subarrays with K Different Integers (Hard) — *atMost(K) - atMost(K-1)*
>> - [ ] LC 1248 — Count Number of Nice Subarrays (Medium) — *odd count = K*
>> - [ ] LC 1004 — Max Consecutive Ones III (Medium) — *flip at most K zeros*
>> - [ ] CF: 2-pointer problems (search "two pointers" tag, 800-1200)
>>
>> [!example]+ **Fri Dec 5 — Partition / Dutch Flag + Merge**
>> - [ ] LC 75 — Sort Colors (Medium) — *three-way partition*
>> - [ ] LC 283 — Move Zeroes (Easy) — *slow pointer for non-zero*
>> - [ ] LC 88 — Merge Sorted Array (Easy) — *backwards merge*
>> - [ ] LC 21 — Merge Two Sorted Lists (Easy) — *dummy head*
>>
>> [!success]+ **Sat Dec 6 — Pattern Review + Medium/Hard**
>> - [ ] Review all 15 patterns — sketch each from memory
>> - [ ] LC 239 — Sliding Window Maximum (Hard) — *deque*
>> - [ ] LC 480 — Sliding Window Median (Hard) — *two heaps*
>> - [ ] LC 727 — Minimum Window Subsequence (Hard) — *DP + two pointers*
>> - [ ] Create Anki cards for each pattern template

---

> [!multi-column] **🧠 RECOGNITION CHECKLIST (Memorize)**
>> [!abstract]+ **When you see → Think this pattern**
>> | Problem Signal | Pattern |
>> |----------------|---------|
>> | Sorted array + target sum/pair | Opposite Ends |
>> | Linked list cycle / middle / palindrome | Fast/Slow |
>> | Subarray/substring + constraint (distinct, sum, count) | Sliding Window |
>> | "At most K" / "At least K" / "Exactly K" | Variable Window (atMost trick) |
>> | In-place sort 0/1/2 or move elements | Dutch Flag / Partition |
>> | Two sorted arrays/lists merge | Merge from End |
>> | Palindrome / symmetric check | Opposite Ends |

---

> [!multi-column] **📺 YOUTUBE RESOURCES (Watch Order)**
>> [!tip]+ **Must-Watch This Week**
>> 1. **NeetCode — "Sliding Window Tutorial"** (23 min) — *best visual explanation*
>>    `https://youtu.be/8ext9G7xspg`
>> 2. **NeetCode — "Two Pointers Tutorial"** (18 min)
>>    `https://youtu.be/2Xc9hV6RngA`
>> 3. **Striver A2Z — "Two Pointers & Sliding Window"** (45 min) — *pattern taxonomy*
>>    `https://youtu.be/uzVOpA4M9RM`
>> 4. **Back To Back SWE — "Minimum Window Substring"** (22 min) — *hard pattern mastered*
>>    `https://youtu.be/YXPyB4XeCRI`
>> 5. **Abdul Bari — "Dutch National Flag Algorithm"** (15 min) — *partition clarity*
>>    `https://youtu.be/oaYR9DzcfFc`

---

> [!multi-column] **🔗 LINKS**
>> - [[goals/weekly/2026-W48|📅 Week 48 Plan]]
>> - [[goals/monthly/2026-12|📅 Monthly Goal]]
>> - [[Home|🏠 Command Center]]