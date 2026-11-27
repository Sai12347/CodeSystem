class Solution:
    def searchRangeMatrix(self, matrix: List[List[int]], target: int) -> List[int]:
        first = None
        last = None
        for r, row in enumerate(matrix):
            for c, v in enumerate(row):
                if v == target:
                    if first is None:
                        first = (r, c)
                    last = (r, c)
        if first is None:
            return [-1, -1, -1, -1]
        return [first[0], first[1], last[0], last[1]]
