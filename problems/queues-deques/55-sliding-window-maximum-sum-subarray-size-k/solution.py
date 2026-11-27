class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        cur = sum(nums[:k])
        max_s = cur
        for i in range(k, len(nums)):
            cur += nums[i] - nums[i - k]
            if cur > max_s:
                max_s = cur
        return max_s
