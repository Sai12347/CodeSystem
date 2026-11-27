class Solution:
    def minCostJump(self, cost: List[int], k: int) -> int:
        n = len(cost)
        dp = [0] * n
        dp[0] = cost[0]
        for i in range(1, n):
            lo = max(0, i - k)
            dp[i] = cost[i] + min(dp[lo:i])
        return dp[n - 1]
