"""
LC 1480. Running Sum of 1d Array
https://leetcode.com/problems/running-sum-of-1d-array/
Difficulty: Easy | Pattern: Prefix sum | Day 1 (2026-12-03)
Time: O(n) | Space: O(1) extra (writes back into nums)
Help: 1 nudge (return a list, not one number)
Key idea: keep a running total and overwrite each slot with it, so no second list is needed.
My note: -
"""


# --- My accepted solution (Day 1) ---
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:

        total = 0

        for i in range(len(nums)):
            total += nums[i]
            nums[i] = total
        return nums


# --- Review notes ---
# - In an interview, say it out loud before overwriting the input:
#   "I'll overwrite nums to save memory. Is that okay?"
# - Full complexity answer: "O(n) time, O(1) extra space."


# --- Re-solve (Day 3, 2026-12-09) --- clean, ~3 min, plan + complexity stated first
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:

        total = 0

        for i in range(len(nums)):
            total += nums[i]
            nums[i] = total
        return nums

# Re-solve review notes:
# - Say "O(1) EXTRA space": I overwrite the input; the output doesn't count. Mention that it mutates the input.
# - Variant without total: for i in range(1, len(nums)): nums[i] += nums[i - 1]
