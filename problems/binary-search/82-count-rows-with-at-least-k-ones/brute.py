class Solution:
    def countRowsWithAtLeastKOnes(self, mat: List[List[int]], k: int) -> int:
        return sum(1 for row in mat if sum(row) >= k)
