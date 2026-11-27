class Solution:
    def maxStockSpan(self, prices: List[int]) -> int:
        n = len(prices)
        best = 0
        for i in range(n):
            p = prices[i]
            j = i
            while j >= 0 and prices[j] <= p:
                j -= 1
            if i - j > best:
                best = i - j
        return best
