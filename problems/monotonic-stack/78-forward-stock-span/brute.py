class Solution:
    def forwardStockSpans(self, prices: List[int]) -> List[int]:
        n = len(prices)
        span = [0] * n
        for i in range(n):
            p = prices[i]
            j = i
            while j < n and prices[j] <= p:
                j += 1
            span[i] = j - i
        return span
