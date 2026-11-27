class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        i = j = 0
        n, m = len(str1), len(str2)
        while i < n and j < m:
            c1 = ord(str1[i]) - 97
            c2 = ord(str2[j]) - 97
            if c1 == c2 or (c1 + 1) % 26 == c2:
                j += 1
            i += 1
        return j == m
