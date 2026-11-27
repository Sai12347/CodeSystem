class Solution:
    def minimumCoins(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [0] * (n + 2)
        dq = deque([n + 1])
        for i in range(n, 0, -1):
            limit = 2 * i + 1
            while dq and dq[0] > limit:
                dq.popleft()
            dp[i] = prices[i - 1] + dp[dq[0]]
            while dq and dp[dq[-1]] >= dp[i]:
                dq.pop()
            dq.append(i)
        return dp[1]
