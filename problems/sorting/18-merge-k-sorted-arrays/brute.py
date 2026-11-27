class Solution:
    def mergeKSortedArrays(self, arrays: List[List[int]]) -> List[int]:
        res = []
        for a in arrays:
            res.extend(a)
        res.sort()
        return res
