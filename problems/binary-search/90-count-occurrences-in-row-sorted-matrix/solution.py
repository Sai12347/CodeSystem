class Solution:
    def countOccurrencesMatrix(self, mat: List[List[int]], target: int) -> int:
        total = 0
        for row in mat:
            if row[0] <= target <= row[-1]:
                total += bisect.bisect_right(row, target) - bisect.bisect_left(row, target)
        return total
