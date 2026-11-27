class Solution:
    def maxProfitWithinKDays(self, prices: List[int], k: int) -> int:
        n = len(prices)
        best = 0
        for j in range(1, n):
            lo = max(0, j - k)
            for i in range(lo, j):
                profit = prices[j] - prices[i]
                if profit > best:
                    best = profit
        return best
