class Solution:
    def smallestCommonElement(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        if m == 1:
            return mat[0][0]
        for x in mat[0]:
            found_all = True
            for r in range(1, m):
                row = mat[r]
                idx = bisect.bisect_left(row, x)
                if idx == n or row[idx] != x:
                    found_all = False
                    break
            if found_all:
                return x
        return -1
