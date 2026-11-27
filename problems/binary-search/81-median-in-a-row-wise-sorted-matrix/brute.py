class Solution:
    def matrixMedian(self, mat: List[List[int]]) -> int:
        vals = sorted(x for row in mat for x in row)
        return vals[len(vals) // 2]
