class Solution:
    def minReplacementsForAnagram(self, s: str, p: str) -> int:
        n, m = len(s), len(p)
        p_freq = [0] * 26
        for ch in p:
            p_freq[ord(ch) - 97] += 1
        ans = m
        for i in range(n - m + 1):
            w_freq = [0] * 26
            for j in range(i, i + m):
                w_freq[ord(s[j]) - 97] += 1
            d = 0
            for c in range(26):
                if p_freq[c] > w_freq[c]:
                    d += p_freq[c] - w_freq[c]
            if d < ans:
                ans = d
        return ans
