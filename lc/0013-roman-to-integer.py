"""
LC 13. Roman to Integer
https://leetcode.com/problems/roman-to-integer/
Difficulty: Easy | Pattern: Hash map | Day 3 (2026-12-11)
Time: O(n) | Space: O(1)
Help: hint level 2 (guided table comparing each symbol with the next one); found the rule myself
Key idea: dict of the 7 single symbols. A symbol is subtracted when it is smaller than the next one,
otherwise added. Loop to len(s) - 1 and always add the last symbol.
My note: -
"""


# --- My accepted solution (Day 3) ---
class Solution:
    def romanToInt(self, s: str) -> int:

        symbol = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000
        }

        total = 0

        for index in range(len(s)-1):
            if symbol[s[index]] >= symbol[s[index+1]]:
                total = total + symbol[s[index]] 

            elif symbol[s[index]] < symbol[s[index+1]]:
                total = total  - symbol[s[index]]

        total = total + symbol[s[-1]]

        return total


# --- Cleaned up after review ---
class Solution:
    def romanToInt(self, s: str) -> int:
        value = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        for i in range(len(s) - 1):
            cur, nxt = value[s[i]], value[s[i + 1]]
            if cur < nxt:
                total -= cur
            else:
                total += cur
        return total + value[s[-1]]


# --- Review notes ---
# - elif with the exact opposite condition -> plain else (one check, no "neither" path).
# - Name repeated lookups (cur, nxt) and use += / -= for readability.
# - Space is O(1): the dict always has 7 entries, whatever the input length.
