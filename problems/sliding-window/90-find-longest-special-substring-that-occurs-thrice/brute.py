class Solution:
    def maximumLengthSpecialThrice(self, s: str) -> int:
        n = len(s)
        counts = {}
        for i in range(n):
            ch = s[i]
            for j in range(i, n):
                if s[j] != ch:
                    break
                key = (ch, j - i + 1)
                counts[key] = counts.get(key, 0) + 1
        ans = -1
        for (_, length), c in counts.items():
            if c >= 3 and length > ans:
                ans = length
        return ans
