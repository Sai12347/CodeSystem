class Solution:
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:
        n = len(s)
        if k > 26 or k > n:
            return 0
        cnt = [0] * 26
        distinct = 0
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            if i >= k:
                out = ord(s[i - k]) - 97
                cnt[out] -= 1
                if cnt[out] == 0:
                    distinct -= 1
            if i >= k - 1 and distinct == k:
                ans += 1
        return ans
