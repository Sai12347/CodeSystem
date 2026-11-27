class Solution:
    def countPartitions(self, n: int, k: int) -> int:
        dp = [[0] * (k + 1) for _ in range(n + 1)]
        dp[0][0] = 1
        for s in range(1, n + 1):
            for parts in range(1, min(s, k) + 1):
                dp[s][parts] = dp[s - 1][parts - 1] + dp[s - parts][parts]
        return dp[n][k]
