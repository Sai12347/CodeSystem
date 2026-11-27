class Solution:
    def minLargestCellLeftToRight(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        min_left = min(grid[r][0] for r in range(m))
        min_right = min(grid[r][n - 1] for r in range(m))
        lo = max(min_left, min_right)
        hi = max(max(row) for row in grid)

        def can_cross(thresh: int) -> bool:
            if n == 1:
                return min_left <= thresh
            vis = [[False] * n for _ in range(m)]
            q = deque()
            for r in range(m):
                if grid[r][0] <= thresh:
                    vis[r][0] = True
                    q.append((r, 0))
            while q:
                r, c = q.popleft()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < m and 0 <= nc < n and not vis[nr][nc] and grid[nr][nc] <= thresh:
                        if nc == n - 1:
                            return True
                        vis[nr][nc] = True
                        q.append((nr, nc))
            return False

        while lo < hi:
            mid = (lo + hi) // 2
            if can_cross(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
