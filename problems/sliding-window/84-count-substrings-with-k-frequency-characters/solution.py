class Solution:
    def numberOfSubstrings(self, s: str, k: int) -> int:
        n = len(s)
        cnt = [0] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cnt[idx] += 1
            while cnt[idx] >= k:
                ans += n - right
                cnt[ord(s[left]) - 97] -= 1
                left += 1
        return ans
