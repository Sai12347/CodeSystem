class Solution:
    def sumOfStockSpans(self, prices: List[int]) -> int:
        n = len(prices)
        total = 0
        for i in range(n):
            p = prices[i]
            j = i
            while j >= 0 and prices[j] <= p:
                j -= 1
            total += i - j
        return total
