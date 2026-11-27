class Solution:
    def kthLargest(self, matrix: List[List[int]], k: int) -> int:
        vals = sorted((x for row in matrix for x in row), reverse=True)
        return vals[k - 1]
