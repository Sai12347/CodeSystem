class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        right = sum(nums)
        left = 0
        ans = [0] * len(nums)
        for i, x in enumerate(nums):
            right -= x
            ans[i] = abs(left - right)
            left += x
        return ans
