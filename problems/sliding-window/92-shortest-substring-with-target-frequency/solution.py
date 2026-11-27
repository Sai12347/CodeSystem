class Solution:
    def minWindowLength(self, s: str, t: str) -> int:
        n, m = len(s), len(t)
        if m > n:
            return 0
        need = [0] * 26
        for ch in t:
            need[ord(ch) - 97] += 1
        missing = m
        left = 0
        ans = n + 1
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if need[idx] > 0:
                missing -= 1
            need[idx] -= 1
            while missing == 0:
                if right - left + 1 < ans:
                    ans = right - left + 1
                lidx = ord(s[left]) - 97
                need[lidx] += 1
                if need[lidx] > 0:
                    missing += 1
                left += 1
        return 0 if ans > n else ans
