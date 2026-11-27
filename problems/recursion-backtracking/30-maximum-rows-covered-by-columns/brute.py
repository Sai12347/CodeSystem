class Solution:
    def maximumRows(self, matrix: List[List[int]], numSelect: int) -> int:
        m, n = len(matrix), len(matrix[0])
        best = 0
        for cols in itertools.combinations(range(n), numSelect):
            cset = set(cols)
            cnt = 0
            for row in matrix:
                if all(row[j] == 0 or j in cset for j in range(n)):
                    cnt += 1
            if cnt > best:
                best = cnt
        return best
