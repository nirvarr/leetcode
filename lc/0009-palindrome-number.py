"""
LC 9. Palindrome Number
https://leetcode.com/problems/palindrome-number/
Difficulty: Easy | Pattern: Math (digits) / two pointers | Day 2 (2026-12-06 to 2026-12-09)
Time: O(d), d = number of digits | Space: O(1) for the digit-math version
Help: none for the string version; step-by-step lessons on two pointers and digit math before writing those two
Key idea: x % 10 takes the last digit, x // 10 chops it off, rev * 10 + digit sticks it on the right of rev. Negatives are never palindromes.
My note: -
"""


# --- Version 1: string reverse (Day 2) ---
class Solution:
    def isPalindrome(self, x: int) -> bool:

        rev = str(x)
        if rev == rev[::-1]:
            return True;
        return False;


# --- Version 2: two pointers on the string (Day 2) ---
class Solution:
    def isPalindrome(self, x: int) -> bool:


        s = str(x)

        left, right = 0, len(s) - 1
      

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                return False
        return True


# --- Version 3: no string, digit math (Day 2) ---
class Solution:
    def isPalindrome(self, x: int) -> bool:
        rev = 0
        temp = x

        if x < 0:
            return False

        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp = temp // 10
        
        
        if x == rev:
            return True
        return False


# --- Review notes ---
# - Return the comparison itself: `return x == rev` (habit to work on).
# - Put the guard clause (`if x < 0: return False`) first, before any setup.
# - In the two-pointer loop, return False early when chars differ; no nesting needed.
# - Python needs no semicolons.
# - Interview line: "O(d) time where d is the number of digits, O(1) extra space."
