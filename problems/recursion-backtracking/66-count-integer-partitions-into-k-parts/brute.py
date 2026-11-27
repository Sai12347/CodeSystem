class Solution:
    def countPartitions(self, n: int, k: int) -> int:
        @lru_cache(maxsize=None)
        def dfs(rem: int, parts: int, min_val: int) -> int:
            if parts == 1:
                return 1 if rem >= min_val else 0
            ways = 0
            limit = rem // parts
            for v in range(min_val, limit + 1):
                ways += dfs(rem - v, parts - 1, v)
            return ways

        return dfs(n, k, 1)
