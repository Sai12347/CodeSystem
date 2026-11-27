class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        nums.sort()
        left, right = 0, len(nums) - 1
        while left < right and nums[left] < 0 and nums[right] > 0:
            s = nums[left] + nums[right]
            if s == 0:
                return nums[right]
            if s < 0:
                left += 1
            else:
                right -= 1
        return -1
