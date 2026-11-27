class Solution:
    def minThresholdPath(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        lo = max(grid[0][0], grid[m - 1][n - 1])
        hi = max(max(row) for row in grid)

        def can_reach(thresh: int) -> bool:
            if m == 1 and n == 1:
                return True
            vis = [[False] * n for _ in range(m)]
            vis[0][0] = True
            q = deque([(0, 0)])
            while q:
                r, c = q.popleft()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < m and 0 <= nc < n and not vis[nr][nc] and grid[nr][nc] <= thresh:
                        if nr == m - 1 and nc == n - 1:
                            return True
                        vis[nr][nc] = True
                        q.append((nr, nc))
            return False

        while lo < hi:
            mid = (lo + hi) // 2
            if can_reach(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
