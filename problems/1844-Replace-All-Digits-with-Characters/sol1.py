# ==========================================================
# 1844. Replace All Digits with Characters
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 0 ms (Beats 100%)
# Memory     : 19.2 MB (Beats 30%)
# Link       : https://leetcode.com/problems/replace-all-digits-with-characters/
# ==========================================================

class Solution:
    def replaceDigits(self, s: str) -> str:
        char=list(s)
        for i in range(1,len(char),2):
            char[i]=chr(ord(char[i-1])+int(char[i]))
        return "".join(char)
        