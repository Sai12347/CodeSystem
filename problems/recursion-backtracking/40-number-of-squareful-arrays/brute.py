class Solution:
    def numSquarefulPerms(self, nums: List[int]) -> int:
        n = len(nums)
        ok = [[False] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                r = math.isqrt(nums[i] + nums[j])
                ok[i][j] = r * r == nums[i] + nums[j]

        dp = [[0] * n for _ in range(1 << n)]
        for i in range(n):
            dp[1 << i][i] = 1
        for mask in range(1, 1 << n):
            for last in range(n):
                ways = dp[mask][last]
                if not ways:
                    continue
                for nxt in range(n):
                    if not ((mask >> nxt) & 1) and ok[last][nxt]:
                        dp[mask | (1 << nxt)][nxt] += ways
        total = sum(dp[(1 << n) - 1])
        for c in Counter(nums).values():
            total //= math.factorial(c)
        return total
