class Solution:
    def countInRange(self, matrix: List[List[int]], low: int, high: int) -> int:
        return sum(1 for row in matrix for x in row if low <= x <= high)
