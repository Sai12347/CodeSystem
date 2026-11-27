class Solution:
    def kthSmallestSquareSum(self, m: int, n: int, k: int) -> int:
        vals = [i * i + j * j for i in range(1, m + 1) for j in range(1, n + 1)]
        vals.sort()
        return vals[k - 1]
