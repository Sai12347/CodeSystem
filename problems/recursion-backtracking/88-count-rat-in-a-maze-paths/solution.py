class Solution:
    def countMazePaths(self, maze: List[List[int]]) -> int:
        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return 0

        def dfs(r: int, c: int) -> int:
            if r == n - 1 and c == n - 1:
                return 1
            maze[r][c] = 0
            total = 0
            if r + 1 < n and maze[r + 1][c] == 1:
                total += dfs(r + 1, c)
            if r > 0 and maze[r - 1][c] == 1:
                total += dfs(r - 1, c)
            if c + 1 < n and maze[r][c + 1] == 1:
                total += dfs(r, c + 1)
            if c > 0 and maze[r][c - 1] == 1:
                total += dfs(r, c - 1)
            maze[r][c] = 1
            return total

        return dfs(0, 0)
