class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        n = len(nums)
        for i in range(n - 1):
            if nums[i] == nums[i + 1]:
                nums[i] *= 2
                nums[i + 1] = 0
        w = 0
        for i in range(n):
            if nums[i] != 0:
                if i != w:
                    nums[w], nums[i] = nums[i], nums[w]
                w += 1
        return nums
