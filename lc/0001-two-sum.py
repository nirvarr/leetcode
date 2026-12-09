"""
LC 1. Two Sum
https://leetcode.com/problems/two-sum/
Difficulty: Easy | Pattern: Hash map | Day 2 (2026-12-05)
Time: O(n) | Space: O(n)
Help: looked up dictionary syntax (had solved it before with the O(n^2) pair check)
Key idea: for each number, check whether the number I need (target - num) is already in the dict; if not, store this number with its index. Check BEFORE storing, or a number can pair with itself.
My note: -
"""


# --- My accepted solution (Day 2) ---
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        track = {}
        diff = 0

        for i, num in enumerate(nums):
            diff = target - num
            if diff in track:
                return i, track[diff]
            else:
                track[num] = i


# --- Cleaned up after review ---
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}  # number -> index
        for i, num in enumerate(nums):
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i


# --- Review notes ---
# - Return a list to match the -> list[int] signature (a bare comma makes a tuple).
# - No need for diff = 0 or an else after return (early-return style).
# - Interview line: "Brute force is O(n^2). I trade memory for speed with a dict,
#   so each lookup is O(1): O(n) time, O(n) space."
