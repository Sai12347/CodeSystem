class Solution:
    def firstRowWithTarget(self, mat: List[List[int]], target: int) -> int:
        n = len(mat[0])
        for r, row in enumerate(mat):
            if row[0] <= target <= row[-1]:
                idx = bisect.bisect_left(row, target)
                if idx < n and row[idx] == target:
                    return r
        return -1
