class Solution:
    def numberOfSubstrings(self, s: str, k: int) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            cnt = [0] * 26
            for j in range(i, n):
                c = ord(s[j]) - 97
                cnt[c] += 1
                if cnt[c] >= k:
                    ans += n - j
                    break
        return ans
