class Solution:
    def daysUntilPriceDrops(self, prices: List[int]) -> List[int]:
        n = len(prices)
        res = [0] * n
        for i in range(n):
            p = prices[i]
            for j in range(i + 1, n):
                if prices[j] < p:
                    res[i] = j - i
                    break
        return res
