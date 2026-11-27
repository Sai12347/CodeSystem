class Solution:
    def countBoundedPermutations(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if n <= 1:
            return 1
        adj = [
            [j for j in range(n) if j != i and abs(nums[i] - nums[j]) <= k]
            for i in range(n)
        ]
        full = (1 << n) - 1
        dp = [[0] * n for _ in range(1 << n)]
        for i in range(n):
            dp[1 << i][i] = 1
        for mask in range(1, full):
            row = dp[mask]
            for last in range(n):
                ways = row[last]
                if ways == 0:
                    continue
                for nxt in adj[last]:
                    if not (mask & (1 << nxt)):
                        dp[mask | (1 << nxt)][nxt] += ways
        return sum(dp[full])
