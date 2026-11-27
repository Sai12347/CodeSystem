class Solution:
    def countLatinSquares(self, grid: List[List[int]]) -> int:
        n = len(grid)
        rows = [set() for _ in range(n)]
        cols = [set() for _ in range(n)]
        empties = []
        for r in range(n):
            for c in range(n):
                v = grid[r][c]
                if v == 0:
                    empties.append((r, c))
                else:
                    if v in rows[r] or v in cols[c]:
                        return 0
                    rows[r].add(v)
                    cols[c].add(v)

        def bt(i: int) -> int:
            if i == len(empties):
                return 1
            r, c = empties[i]
            total = 0
            for d in range(1, n + 1):
                if d not in rows[r] and d not in cols[c]:
                    rows[r].add(d)
                    cols[c].add(d)
                    total += bt(i + 1)
                    rows[r].remove(d)
                    cols[c].remove(d)
            return total

        return bt(0)
