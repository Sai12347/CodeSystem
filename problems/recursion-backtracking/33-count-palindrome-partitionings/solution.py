class Solution:
    def countPalindromePartitions(self, s: str) -> int:
        n = len(s)
        pal = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or pal[i + 1][j - 1]):
                    pal[i][j] = True

        @lru_cache(maxsize=None)
        def dfs(start: int) -> int:
            if start == n:
                return 1
            total = 0
            for end in range(start, n):
                if pal[start][end]:
                    total += dfs(end + 1)
            return total

        return dfs(0)
