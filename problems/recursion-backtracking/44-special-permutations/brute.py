class Solution:
    def specialPerm(self, nums: List[int]) -> int:
        MOD = 1_000_000_007
        n = len(nums)
        adj = [
            [j for j in range(n) if i != j and (nums[i] % nums[j] == 0 or nums[j] % nums[i] == 0)]
            for i in range(n)
        ]
        full = (1 << n) - 1

        @lru_cache(maxsize=None)
        def dfs(mask: int, last: int) -> int:
            if mask == full:
                return 1
            total = 0
            for nxt in adj[last]:
                if not ((mask >> nxt) & 1):
                    total = (total + dfs(mask | (1 << nxt), nxt)) % MOD
            return total

        ans = 0
        for i in range(n):
            ans = (ans + dfs(1 << i, i)) % MOD
        return ans
