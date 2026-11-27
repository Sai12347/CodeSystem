class Solution:
    def firstRowWithTarget(self, mat: List[List[int]], target: int) -> int:
        for r, row in enumerate(mat):
            if target in row:
                return r
        return -1
