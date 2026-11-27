class Solution:
    def smallestCommonElement(self, mat: List[List[int]]) -> int:
        common = set(mat[0])
        for row in mat[1:]:
            common &= set(row)
        return min(common) if common else -1
