class Solution:
    def strictStockSpans(self, prices: List[int]) -> List[int]:
        n = len(prices)
        span = [0] * n
        for i in range(n):
            p = prices[i]
            j = i - 1
            while j >= 0 and prices[j] < p:
                j -= 1
            span[i] = i - j
        return span
