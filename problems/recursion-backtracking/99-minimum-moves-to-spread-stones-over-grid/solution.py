class Solution:
    def minimumMoves(self, grid: List[List[int]]) -> int:
        zeros: list[tuple[int, int]] = []
        extras: list[list[int]] = []
        for r in range(3):
            for c in range(3):
                if grid[r][c] == 0:
                    zeros.append((r, c))
                elif grid[r][c] > 1:
                    extras.append([r, c, grid[r][c] - 1])

        k = len(zeros)
        m = len(extras)
        best = 10**9

        def dfs(idx: int, cost: int) -> None:
            nonlocal best
            if cost >= best:
                return
            if idx == k:
                best = cost
                return
            zr, zc = zeros[idx]
            for j in range(m):
                if extras[j][2] > 0:
                    extras[j][2] -= 1
                    dfs(idx + 1, cost + abs(zr - extras[j][0]) + abs(zc - extras[j][1]))
                    extras[j][2] += 1

        dfs(0, 0)
        return best
