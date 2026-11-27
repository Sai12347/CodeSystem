class Solution:
    def minimumMoves(self, grid: List[List[int]]) -> int:
        zeros = []
        extras = []
        for r in range(3):
            for c in range(3):
                if grid[r][c] == 0:
                    zeros.append((r, c))
                elif grid[r][c] > 1:
                    for _ in range(grid[r][c] - 1):
                        extras.append((r, c))
        if not zeros:
            return 0
        from itertools import permutations
        ans = float('inf')
        for perm in permutations(extras):
            cost = sum(abs(zr - er) + abs(zc - ec) for (zr, zc), (er, ec) in zip(zeros, perm))
            ans = min(ans, cost)
        return ans
