class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        diff = 0
        ans = n
        for i in range(2 * n - 1):
            expected = "0" if (i & 1) == 0 else "1"
            if s[i % n] != expected:
                diff += 1
            if i >= n:
                old_exp = "0" if ((i - n) & 1) == 0 else "1"
                if s[(i - n) % n] != old_exp:
                    diff -= 1
            if i >= n - 1:
                flips = diff if diff < n - diff else n - diff
                if flips < ans:
                    ans = flips
        return ans
