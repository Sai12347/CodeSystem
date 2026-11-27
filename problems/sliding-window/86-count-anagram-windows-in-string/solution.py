class Solution:
    def countAnagramSubstrings(self, s: str, p: str) -> int:
        n, m = len(s), len(p)
        if m > n:
            return 0
        diff = [0] * 26
        for ch in p:
            diff[ord(ch) - 97] -= 1
        nonzero = sum(1 for x in diff if x != 0)
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if diff[idx] == 0:
                nonzero += 1
            diff[idx] += 1
            if diff[idx] == 0:
                nonzero -= 1
            if i >= m:
                out = ord(s[i - m]) - 97
                if diff[out] == 0:
                    nonzero += 1
                diff[out] -= 1
                if diff[out] == 0:
                    nonzero -= 1
            if i >= m - 1 and nonzero == 0:
                ans += 1
        return ans
