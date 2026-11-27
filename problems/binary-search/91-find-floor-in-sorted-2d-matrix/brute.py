class Solution:
    def findFloorMatrix(self, mat: List[List[int]], target: int) -> int:
        ans = -1
        for row in mat:
            for x in row:
                if x <= target and x > ans:
                    ans = x
        return ans
