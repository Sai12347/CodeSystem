class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        n = len(s)
        max_ones = 0
        max_zeros = 0
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            run = j - i
            if s[i] == '1':
                if run > max_ones:
                    max_ones = run
            else:
                if run > max_zeros:
                    max_zeros = run
            i = j
        return max_ones > max_zeros
