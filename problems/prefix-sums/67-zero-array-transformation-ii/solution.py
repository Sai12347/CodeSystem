class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        q = len(queries)
        diff = [0] * (n + 1)
        cur = 0
        k = 0
        for i, need in enumerate(nums):
            while cur + diff[i] < need:
                if k == q:
                    return -1
                l, r, val = queries[k]
                k += 1
                if r >= i:
                    diff[l if l > i else i] += val
                    diff[r + 1] -= val
            cur += diff[i]
        return k
