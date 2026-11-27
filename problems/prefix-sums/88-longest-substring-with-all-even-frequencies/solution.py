class Solution:
    def longestEvenFreqSubstring(self, s: str) -> int:
        first = [-2] * 1024
        first[0] = -1
        mask = 0
        ans = 0
        for i, ch in enumerate(s):
            mask ^= 1 << (ord(ch) - 97)
            if first[mask] != -2:
                length = i - first[mask]
                if length > ans:
                    ans = length
            else:
                first[mask] = i
        return ans
