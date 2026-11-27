class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        best = 0
        for i in range(n):
            mn = nums[i]
            s = 0
            for j in range(i, n):
                v = nums[j]
                if v < mn:
                    mn = v
                s += v
                prod = mn * s
                if prod > best:
                    best = prod
        return best % MOD
