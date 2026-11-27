class Solution:
    def nextGreaterOrEqualRight(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        for i in range(n):
            v = nums[i]
            for j in range(i + 1, n):
                if nums[j] >= v:
                    res[i] = nums[j]
                    break
        return res
