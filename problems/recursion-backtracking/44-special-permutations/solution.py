class Solution:
    def specialPerm(self, nums: List[int]) -> int:
        MOD = 1_000_000_007
        n = len(nums)
        adj = [
            [(j, 1 << j) for j in range(n) if i != j and (nums[i] % nums[j] == 0 or nums[j] % nums[i] == 0)]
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
                if not ways:
                    continue
                for nxt, bit in adj[last]:
                    if not (mask & bit):
                        nrow = dp[mask | bit]
                        v = nrow[nxt] + ways
                        nrow[nxt] = v - MOD if v >= MOD else v

        return sum(dp[full]) % MOD
