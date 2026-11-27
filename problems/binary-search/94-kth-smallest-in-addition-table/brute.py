class Solution:
    def kthSmallestAdditionTable(self, rowVals: List[int], colVals: List[int], k: int) -> int:
        vals = [a + b for a in rowVals for b in colVals]
        vals.sort()
        return vals[k - 1]
