class Solution:
    def countEvenFreqSubstrings(self, s: str) -> int:
        cnt = [0] * 1024
        cnt[0] = 1
        mask = 0
        ans = 0
        for ch in s:
            mask ^= 1 << (ord(ch) - 97)
            ans += cnt[mask]
            cnt[mask] += 1
        return ans
