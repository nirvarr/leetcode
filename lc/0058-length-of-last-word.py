"""
LC 58. Length of Last Word
https://leetcode.com/problems/length-of-last-word/
Difficulty: Easy | Pattern: Strings (scan from the end) | Day 4 (2026-12-17)
Time: O(n) worst case | Space: O(1)
Help: none (solved before the lesson)
Key idea: walk backwards from the end: first skip trailing spaces, then count letters until the
next space or the start of the string.
My note: -
"""


# --- My accepted solution (Day 4) ---
class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        
        index = len(s) - 1
        lastword_length = 0

       
        for i in range(index, -1, -1):
            if s[i] == " ":
                index = index - 1
            else:
                break
      
        for z in range(index, -1, -1):
            if s[z] != " ":
                lastword_length += 1
            else: 
                break
            
        return lastword_length


# --- Cleaned up after review ---
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        while s[i] == " ":              # skip trailing spaces (a word always exists)
            i -= 1
        length = 0
        while i >= 0 and s[i] != " ":   # count the last word's letters
            length += 1
            i -= 1
        return length


# --- Review notes ---
# - Two while loops read better than "for ... else: break" when the loop exists to move a pointer.
# - One-liner alternative: len(s.split()[-1]) -> O(n) time but O(n) extra space (builds a list).
# - Edge cases: assumed (constraints guarantee at least one word, so the skip loop can't run off the start).
