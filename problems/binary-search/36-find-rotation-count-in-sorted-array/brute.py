class Solution:
    def findRotationCount(self, nums: List[int]) -> int:
        return nums.index(min(nums))
