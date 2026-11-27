class Solution:
    def findMazePaths(self, maze: List[List[int]]) -> List[str]:
        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return []
        res: list[str] = []
        path: list[str] = []
        dirs = (("D", 1, 0), ("L", 0, -1), ("R", 0, 1), ("U", -1, 0))

        def dfs(r: int, c: int) -> None:
            if r == n - 1 and c == n - 1:
                res.append("".join(path))
                return
            maze[r][c] = 0
            for ch, dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 1:
                    path.append(ch)
                    dfs(nr, nc)
                    path.pop()
            maze[r][c] = 1

        dfs(0, 0)
        return res
