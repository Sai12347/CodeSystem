class Solution:
    def longestWithoutForbidden(self, s: str, forbidden: str) -> int:
        bad = [False] * 26
        for ch in forbidden:
            bad[ord(ch) - 97] = True
        cur = 0
        ans = 0
        for ch in s:
            if bad[ord(ch) - 97]:
                cur = 0
            else:
                cur += 1
                if cur > ans:
                    ans = cur
        return ans
