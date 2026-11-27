class Solution:
    def maxOfMinimums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-(10**18)] * n
        for i in range(n):
            mn = nums[i]
            for j in range(i, n):
                if nums[j] < mn:
                    mn = nums[j]
                idx = j - i
                if mn > res[idx]:
                    res[idx] = mn
        return res
