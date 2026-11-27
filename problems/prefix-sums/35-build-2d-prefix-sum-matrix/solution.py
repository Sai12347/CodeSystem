class Solution:
    def buildPrefixMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        res = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                val = grid[i][j]
                if i > 0:
                    val += res[i - 1][j]
                if j > 0:
                    val += res[i][j - 1]
                if i > 0 and j > 0:
                    val -= res[i - 1][j - 1]
                res[i][j] = val
        return res
