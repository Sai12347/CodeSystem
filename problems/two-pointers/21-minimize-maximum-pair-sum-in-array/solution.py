class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        left, right = 0, len(nums) - 1
        best = 0
        while left < right:
            s = nums[left] + nums[right]
            if s > best:
                best = s
            left += 1
            right -= 1
        return best
