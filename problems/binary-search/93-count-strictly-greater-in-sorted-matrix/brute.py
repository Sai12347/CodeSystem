class Solution:
    def countStrictlyGreater(self, matrix: List[List[int]], target: int) -> int:
        return sum(1 for row in matrix for x in row if x > target)
