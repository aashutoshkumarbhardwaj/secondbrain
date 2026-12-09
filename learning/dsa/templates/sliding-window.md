---
topic: Sliding Window
problems_solved: 0
next_review: 2026-12-09
---

## Recognition Checklist
- Subarray/substring with constraint → sliding window
- Min/Max length subarray meeting condition
- "At most K different characters" → variable window

## Canonical Problems
- LC 209 (minimum size) - https://leetcode.com/problems/minimum-size-subarray-sum/
- LC 3 (longest substring) - https://leetcode.com/problems/longest-substring-without-repeating-characters/
- LC 1004 (max consecutive ones) - https://leetcode.com/problems/max-consecutive-ones-iii/
- LC 424 (char replacement) - https://leetcode.com/problems/longest-repeating-character-replacement/
- LC 76 (minimum window substring) - https://leetcode.com/problems/minimum-window-substring/
- LC 992 (subarrays with K) - https://leetcode.com/problems/subarrays-with-k-different-integers/
- CF 904 (fruit baskets) - https://codeforces.com/problemset/problem/904
- CC CHEFNITEL - https://www.codechef.com/problems/CHEFNITEL

## Implementation Template
```python
l = 0
for r in range(len(arr)):
    # expand window
    while condition_violated:
        # shrink window
        arr[l] = arr[l+1]  # or remove from set/map
        l += 1
    # update answer with window size (r - l + 1)
```

## Pitfall Warning
- Empty array edge case
- Off-by-one in window size (r - l + 1)
- At-most-K vs Exactly-K (LC 992 uses at-most-K trick)

## Next Target
- CF 965B (exercise plan)
- CC CHINOMSub (sliding window variant)