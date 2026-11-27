class Solution:
    def minSubmatrixWindow(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        cols = n - k + 1
        rows = m - k + 1
        row_min = [[0] * cols for _ in range(m)]
        for r in range(m):
            row = grid[r]
            dq = deque()
            for c in range(n):
                val = row[c]
                while dq and row[dq[-1]] >= val:
                    dq.pop()
                dq.append(c)
                if dq[0] <= c - k:
                    dq.popleft()
                if c >= k - 1:
                    row_min[r][c - k + 1] = row[dq[0]]
        res = [[0] * cols for _ in range(rows)]
        for c in range(cols):
            dq = deque()
            for r in range(m):
                val = row_min[r][c]
                while dq and row_min[dq[-1]][c] >= val:
                    dq.pop()
                dq.append(r)
                if dq[0] <= r - k:
                    dq.popleft()
                if r >= k - 1:
                    res[r - k + 1][c] = row_min[dq[0]][c]
        return res
