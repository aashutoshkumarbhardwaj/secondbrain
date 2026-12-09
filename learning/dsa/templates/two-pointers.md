---
topic: Two Pointers
problems_solved: 1
next_review: 2026-12-09
---

## Recognition Checklist
- Array/string sorted → consider two pointers at ends
- Pair/triplet with target → move pointers based on sum
- Palindrome check → compare from both ends

## Canonical Problems
- LC 167 (pair sum) - https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
- LC 15 (3Sum) - https://leetcode.com/problems/3sum/
- LC 11 (container with most water) - https://leetcode.com/problems/container-with-most-water/
- LC 42 (trapping rain water) - https://leetcode.com/problems/trapping-rain-water/
- CF 1791C (prepend and append) - https://codeforces.com/problemset/problem/1791/C
- CC INQTRIO - https://www.codechef.com/problems/INQTRIO

## Implementation Template
```python
l, r = 0, len(arr) - 1
while l < r:
    # logic here: compare, match, or move
    if condition_met:
        return result
    elif condition_less:
        l += 1
    else:
        r -= 1
```

## Pitfall Warning
- 1-indexed output (LC 167, 11)
- Duplicate handling (LC 15)
- Empty edge case (LC 125)

## Next Target
- CF 149 (subsequence)
- CC CHINOMSub (sliding window variant)