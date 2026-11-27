class Solution:
    def rightmostColumnWithZero(self, mat: List[List[int]]) -> int:
        ans = -1
        for row in mat:
            for c, v in enumerate(row):
                if v == 0 and c > ans:
                    ans = c
        return ans
