class Solution:
    def countDominoTilings(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        board = [row[:] for row in grid]

        def bt(pos: int) -> int:
            while pos < m * n and board[pos // n][pos % n] == 1:
                pos += 1
            if pos == m * n:
                return 1
            r, c = divmod(pos, n)
            total = 0
            if c + 1 < n and board[r][c + 1] == 0:
                board[r][c] = board[r][c + 1] = 1
                total += bt(pos + 2)
                board[r][c] = board[r][c + 1] = 0
            if r + 1 < m and board[r + 1][c] == 0:
                board[r][c] = board[r + 1][c] = 1
                total += bt(pos + 1)
                board[r][c] = board[r + 1][c] = 0
            return total

        return bt(0)
