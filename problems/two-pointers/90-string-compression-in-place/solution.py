class Solution:
    def compressedLength(self, s: str) -> int:
        n = len(s)
        i = 0
        total = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            run = j - i
            total += 1
            if run > 1:
                total += len(str(run))
            i = j
        return total
