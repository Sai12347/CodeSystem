class Solution:
    def containsNearAnagram(self, s: str, p: str, k: int) -> bool:
        n, m = len(s), len(p)
        if m > n:
            return False
        if k >= m:
            return True
        p_freq = [0] * 26
        for ch in p:
            p_freq[ord(ch) - 97] += 1
        w_freq = [0] * 26
        deficit = m
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if w_freq[idx] < p_freq[idx]:
                deficit -= 1
            w_freq[idx] += 1
            if i >= m:
                out = ord(s[i - m]) - 97
                w_freq[out] -= 1
                if w_freq[out] < p_freq[out]:
                    deficit += 1
            if i >= m - 1 and deficit <= k:
                return True
        return False
