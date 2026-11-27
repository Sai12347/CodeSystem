class Solution:
    def longestEvenFreqSubstring(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            mask = 0
            for j in range(i, n):
                mask ^= 1 << (ord(s[j]) - 97)
                if mask == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans
