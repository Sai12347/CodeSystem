class Solution:
    def longestWPI(self, hours: List[int]) -> int:
        n = len(hours)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if hours[j] > 8 else -1
                if bal > 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans
