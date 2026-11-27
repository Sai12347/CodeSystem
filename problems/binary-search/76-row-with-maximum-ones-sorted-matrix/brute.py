class Solution:
    def rowWithMaxOnes(self, mat: List[List[int]]) -> int:
        best_row = 0
        best_cnt = -1
        for r, row in enumerate(mat):
            cnt = sum(row)
            if cnt > best_cnt:
                best_cnt = cnt
                best_row = r
        return best_row
