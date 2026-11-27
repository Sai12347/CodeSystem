class Solution:
    def countBalancedSplits(self, nums: List[int]) -> int:
        total = sum(nums)
        if total % 2 != 0:
            return 0
        target = total // 2
        left = 0
        ans = 0
        for i in range(len(nums) - 1):
            left += nums[i]
            if left == target:
                ans += 1
        return ans
