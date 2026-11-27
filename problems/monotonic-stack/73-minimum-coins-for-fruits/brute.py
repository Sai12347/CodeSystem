class Solution:
    def minimumCoins(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [0] * (n + 2)
        if n <= 600:
            for i in range(n, 0, -1):
                hi = min(n + 1, 2 * i + 1)
                dp[i] = prices[i - 1] + min(dp[j] for j in range(i + 1, hi + 1))
            return dp[1]
        heap = [(0, n + 1)]
        for i in range(n, 0, -1):
            limit = 2 * i + 1
            while heap[0][1] > limit:
                heapq.heappop(heap)
            dp[i] = prices[i - 1] + heap[0][0]
            heapq.heappush(heap, (dp[i], i))
        return dp[1]
