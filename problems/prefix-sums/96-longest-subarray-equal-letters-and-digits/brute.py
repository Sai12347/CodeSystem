class Solution:
    def longestEqualLettersDigits(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if s[j].isalpha() else -1
                if bal == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans
