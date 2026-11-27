class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        n = len(s)
        if k <= 1:
            return n
        max_unique = len(set(s))
        best = 0
        for target_unique in range(1, max_unique + 1):
            freq = [0] * 26
            unique = 0
            at_least_k = 0
            left = 0
            for right, ch in enumerate(s):
                idx = ord(ch) - 97
                if freq[idx] == 0:
                    unique += 1
                freq[idx] += 1
                if freq[idx] == k:
                    at_least_k += 1
                while unique > target_unique:
                    lidx = ord(s[left]) - 97
                    if freq[lidx] == k:
                        at_least_k -= 1
                    freq[lidx] -= 1
                    if freq[lidx] == 0:
                        unique -= 1
                    left += 1
                if unique == target_unique and unique == at_least_k:
                    cur = right - left + 1
                    if cur > best:
                        best = cur
        return best
