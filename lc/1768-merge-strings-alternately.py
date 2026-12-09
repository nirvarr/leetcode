"""
LC 1768. Merge Strings Alternately
https://leetcode.com/problems/merge-strings-alternately/
Difficulty: Easy | Pattern: Strings / two indexes | Day 1 (2026-12-03)
Time: O(n + m) | Space: O(n + m) for the output
Help: bug-finding hints on the first draft; min() + slicing hint for the rewrite
Key idea: loop up to the shorter length, then add the leftovers of BOTH words (one is just empty).
My note: -
"""


# --- My accepted solution (Day 1, first version: three cases) ---
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        merged_str = []

        if len(word1) == len(word2):
            for i in range(len(word1)):
                merged_str.append(word1[i])
                merged_str.append(word2[i])
            res = "".join(merged_str)
            return res

        elif len(word1) > len(word2):
            for i in range(len(word2)):
                merged_str.append(word1[i])
                merged_str.append(word2[i])

            for i in range(len(word2), len(word1)):
                merged_str.append(word1[i])
            res = "".join(merged_str)
            return res

        elif len(word2) > len(word1):
            for i in range(len(word1)):
                merged_str.append(word1[i])
                merged_str.append(word2[i])

            for i in range(len(word1), len(word2)):
                merged_str.append(word2[i])
            res = "".join(merged_str)
            return res


# --- My rewrite after review (Day 1): one loop, no if/elif ---
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        merged_str = []

        lim = min(len(word1), len(word2))

        for i in range(lim):
            merged_str.append(word1[i])
            merged_str.append(word2[i])
        merged_str.append(word1[lim:])
        merged_str.append(word2[lim:])

        res = "".join(merged_str)
        return res


# --- Review notes ---
# - When the same loop appears three times, look for one shape that covers every case.
# - Build strings with a list + "".join(...) at the end, not s += piece in a loop.
