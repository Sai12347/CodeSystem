class Solution:
    def countEvenFreqSubstrings(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            mask = 0
            for j in range(i, n):
                mask ^= 1 << (ord(s[j]) - 97)
                if mask == 0:
                    ans += 1
        return ans
