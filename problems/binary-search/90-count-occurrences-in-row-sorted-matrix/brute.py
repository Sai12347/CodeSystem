class Solution:
    def countOccurrencesMatrix(self, mat: List[List[int]], target: int) -> int:
        return sum(1 for row in mat for x in row if x == target)
