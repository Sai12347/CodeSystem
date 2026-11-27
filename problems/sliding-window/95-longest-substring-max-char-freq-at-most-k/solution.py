class Solution:
    def longestMaxFreqAtMostK(self, s: str, k: int) -> int:
        cnt = [0] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cnt[idx] += 1
            while cnt[idx] > k:
                cnt[ord(s[left]) - 97] -= 1
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans
