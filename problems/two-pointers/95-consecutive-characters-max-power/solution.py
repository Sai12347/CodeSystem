class Solution:
    def maxPower(self, s: str) -> int:
        n = len(s)
        best = 0
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            if j - i > best:
                best = j - i
            i = j
        return best
