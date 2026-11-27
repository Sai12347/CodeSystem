class Solution:
    def minCostJump(self, cost: List[int], k: int) -> int:
        n = len(cost)
        dp = [0] * n
        dp[0] = cost[0]
        dq: deque[int] = deque([0])
        for i in range(1, n):
            while dq[0] < i - k:
                dq.popleft()
            dp[i] = dp[dq[0]] + cost[i]
            while dq and dp[dq[-1]] >= dp[i]:
                dq.pop()
            dq.append(i)
        return dp[n - 1]
