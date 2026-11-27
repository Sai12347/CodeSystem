class Solution:
    def maximumRows(self, matrix: List[List[int]], numSelect: int) -> int:
        m = len(matrix)
        n = len(matrix[0])
        row_masks = [0] * m
        for i in range(m):
            mask = 0
            for j in range(n):
                if matrix[i][j]:
                    mask |= 1 << j
            row_masks[i] = mask

        best = 0

        def dfs(col: int, left: int, chosen: int) -> None:
            nonlocal best
            if left == 0:
                cnt = 0
                for rm in row_masks:
                    if (rm & chosen) == rm:
                        cnt += 1
                if cnt > best:
                    best = cnt
                return
            if n - col < left:
                return
            dfs(col + 1, left - 1, chosen | (1 << col))
            dfs(col + 1, left, chosen)

        dfs(0, numSelect, 0)
        return best
