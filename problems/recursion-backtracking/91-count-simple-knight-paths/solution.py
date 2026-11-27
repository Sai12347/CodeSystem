class Solution:
    def countKnightPaths(self, rows: int, cols: int, startRow: int, startCol: int, k: int) -> int:
        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        visited = [[False] * cols for _ in range(rows)]
        visited[startRow][startCol] = True

        def dfs(r: int, c: int, rem: int) -> int:
            if rem == 0:
                return 1
            total = 0
            for dr, dc in moves:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                    visited[nr][nc] = True
                    total += dfs(nr, nc, rem - 1)
                    visited[nr][nc] = False
            return total

        return dfs(startRow, startCol, k)
