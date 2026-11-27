class Solution:
    def countBoundedParentheses(self, n: int, maxDepth: int) -> int:
        total = 2 * n

        @lru_cache(maxsize=None)
        def dfs(pos: int, depth: int) -> int:
            rem = total - pos
            if depth < 0 or depth > maxDepth or depth > rem:
                return 0
            if pos == total:
                return 1 if depth == 0 else 0
            return dfs(pos + 1, depth + 1) + dfs(pos + 1, depth - 1)

        return dfs(0, 0)
