"""
LC 66. Plus One
https://leetcode.com/problems/plus-one/
Difficulty: Easy | Pattern: Arrays (digit math, carry) | Day 4 (2026-12-17)
Time: O(n) | Space: O(n) first version, O(1) extra in-place version
Help: talked the plan through first; 2 nudge questions (when does the carry stop? when does the list grow?)
Key idea: walk from the right; a 9 becomes 0 and passes the carry left; the first digit that isn't 9
absorbs the carry and everything to its left is unchanged. Only all-9s grows the list.
My note: -
"""


# --- My accepted solution (Day 4) ---
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        
        result = []
        list_length = len(digits) - 1
        token_in_hand = 1
        idx = 0

         # 999
        for i in range(list_length, -1, -1):
            #print(digits[i])
            if token_in_hand == 1:
                if digits[i] == 9:
                    result.insert(idx, 0)
                    idx += 1
                    token_in_hand = 1
                else:
                    #print("jug er age")
                    result.insert(idx, digits[i] + 1)
                    #print(digits[i] + 1)
                    idx += 1
                    token_in_hand = 0
                    #print("ber hoisi")
            else:
                result.insert(idx, digits[i])
                idx += 1
                
        #result = result.reverse()
        if token_in_hand == 1:
            result.insert(len(result), 1)

        return result[::-1]


# --- Optimisation challenge: in place (Day 4, 2026-12-19) ---
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        
        list_length = len(digits) - 1
        token_in_hand = 1
     
        while list_length >= 0 and token_in_hand == 1:
            if digits[list_length] == 9:
                digits[list_length] = 0
            else:
                digits[list_length] += 1
                token_in_hand = 0
            list_length -= 1

        if token_in_hand == 1:
            digits.insert(0, 1)
        
        return digits


# --- Review notes ---
# - result.insert(idx, x) with idx == len(result) is just result.append(x).
# - Once the carry is used up, nothing to the left changes: return early instead of copying the rest.
# - In-place version: O(1) extra space; the while condition stops as soon as the carry is used up.
# - Edge cases: handled (all 9s grows the list); assumed non-empty, no leading zeros (constraints).
