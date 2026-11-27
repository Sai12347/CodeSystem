class Solution:
    def latestDayToCross(self, row: int, col: int, cells: List[List[int]]) -> int:
        n = row * col
        top = n
        bot = n + 1
        parent = list(range(n + 2))
        land = [[False] * col for _ in range(row)]

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for day in range(len(cells) - 1, -1, -1):
            r, c = cells[day][0] - 1, cells[day][1] - 1
            land[r][c] = True
            idx = r * col + c
            if r == 0:
                union(idx, top)
            if r == row - 1:
                union(idx, bot)
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < row and 0 <= nc < col and land[nr][nc]:
                    union(idx, nr * col + nc)
            if find(top) == find(bot):
                return day
        return 0
