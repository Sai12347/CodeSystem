class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        n = len(nums)
        diff = [0] * (n + 1)
        for l, r in queries:
            diff[l] += 1
            diff[r + 1] -= 1
        cov = 0
        for i, v in enumerate(nums):
            cov += diff[i]
            if cov < v:
                return False
        return True
