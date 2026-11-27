class Solution:
    def countUniqueCharSubstrings(self, s: str) -> int:
        last = [-1] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if last[idx] >= left:
                left = last[idx] + 1
            last[idx] = right
            ans += right - left + 1
        return ans
