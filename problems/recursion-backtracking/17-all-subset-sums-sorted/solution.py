class Solution:
    def subsetSumsSorted(self, nums: List[int]) -> List[int]:
        res = [0]
        for x in nums:
            merged: List[int] = []
            i = j = 0
            m = len(res)
            while i < m and j < m:
                a = res[i]
                b = res[j] + x
                if a <= b:
                    merged.append(a)
                    i += 1
                else:
                    merged.append(b)
                    j += 1
            while i < m:
                merged.append(res[i])
                i += 1
            while j < m:
                merged.append(res[j] + x)
                j += 1
            res = merged
        return res
