class Solution:
    def latestDayToCross(self, row: int, col: int, cells: List[List[int]]) -> int:
        def can_cross(day: int) -> bool:
            grid = [[0] * col for _ in range(row)]
            for i in range(day):
                r, c = cells[i]
                grid[r - 1][c - 1] = 1
            q = deque()
            for c in range(col):
                if grid[0][c] == 0:
                    grid[0][c] = 1
                    q.append((0, c))
            while q:
                r, c = q.popleft()
                if r == row - 1:
                    return True
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 0:
                        if nr == row - 1:
                            return True
                        grid[nr][nc] = 1
                        q.append((nr, nc))
            return False

        lo, hi = 0, len(cells)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_cross(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
