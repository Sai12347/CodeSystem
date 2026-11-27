class Solution:
    def longestEqualLettersDigits(self, s: str) -> int:
        first = {0: -1}
        bal = 0
        ans = 0
        for i, ch in enumerate(s):
            bal += 1 if ch.isalpha() else -1
            if bal in first:
                length = i - first[bal]
                if length > ans:
                    ans = length
            else:
                first[bal] = i
        return ans
