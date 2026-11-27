class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        cnt = [0] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cnt[idx] += 1
            while cnt[idx] > 2:
                cnt[ord(s[left]) - 97] -= 1
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans
