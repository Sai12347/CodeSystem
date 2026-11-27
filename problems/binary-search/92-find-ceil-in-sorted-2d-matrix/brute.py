class Solution:
    def findCeilMatrix(self, mat: List[List[int]], target: int) -> int:
        ans = None
        for row in mat:
            for x in row:
                if x >= target and (ans is None or x < ans):
                    ans = x
        return -1 if ans is None else ans
