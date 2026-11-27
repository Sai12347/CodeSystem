class Solution:
    def countArrangement(self, n: int) -> int:
        compat = [[] for _ in range(n + 1)]
        for pos in range(1, n + 1):
            for val in range(1, n + 1):
                if pos % val == 0 or val % pos == 0:
                    compat[pos].append(val - 1)

        @lru_cache(maxsize=None)
        def dfs(pos: int, mask: int) -> int:
            if pos == 0:
                return 1
            total = 0
            for bit_idx in compat[pos]:
                if not ((mask >> bit_idx) & 1):
                    total += dfs(pos - 1, mask | (1 << bit_idx))
            return total

        return dfs(n, 0)
