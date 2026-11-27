class Solution:
    def minWindowSubsequenceLength(self, s1: str, s2: str) -> int:
        m, n = len(s1), len(s2)
        min_len = float('inf')
        i = 0
        while i < m:
            j = 0
            while i < m and j < n:
                if s1[i] == s2[j]:
                    j += 1
                i += 1
            if j < n:
                break
            # Backtrack
            end = i - 1
            j = n - 1
            k = end
            while k >= 0 and j >= 0:
                if s1[k] == s2[j]:
                    j -= 1
                k -= 1
            start = k + 1
            min_len = min(min_len, end - start + 1)
            i = start + 1
        return min_len if min_len != float('inf') else -1
