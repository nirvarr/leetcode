"""
LC 14. Longest Common Prefix
https://leetcode.com/problems/longest-common-prefix/
Difficulty: Easy | Pattern: Strings (vertical scan) | Day 3 (2026-12-11 to 2026-12-15)
Time: O(n * m) (n words, m = shortest length) | Space: O(1) extra besides the output
Help: hint level 2 (column-by-column picture + 4 nudges on the draft); asked for an explanation of the min(...) line
Key idea: scan column by column up to the shortest word's length; compare every word's letter in that
column with the first word's letter; stop and return at the first mismatch.
My note: -
"""


# --- My accepted solution (Day 3) ---
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:

        
        lcp = ""

        min_length = min(len(w) for w in strs) #explain this line
      

        for c in range(min_length):
            tmp = strs[0][c]
            for r in range(len(strs)):
                #print(r)
                if strs[r][c] != tmp:
                    return lcp
            lcp += tmp
                
                    
        return lcp


# --- Cleaned up after review ---
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        shortest = min(len(w) for w in strs)
        for c in range(shortest):
            ch = strs[0][c]
            for word in strs[1:]:
                if word[c] != ch:
                    return strs[0][:c]      # first c letters all matched
        return strs[0][:shortest]


# --- Review notes ---
# - "prefix" = must start at index 0 (misread: thought "www", a common suffix, was the answer).
# - No need to build lcp: on a mismatch at column c the answer is strs[0][:c].
# - Compare words 1..n-1 to word 0 (word 0 vs itself is a wasted check).
