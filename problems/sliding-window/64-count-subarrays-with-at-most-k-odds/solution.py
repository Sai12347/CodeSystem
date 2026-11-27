class Solution:
    def countSubarraysAtMostKOdds(self, nums: List[int], k: int) -> int:
        left = 0
        odds = 0
        ans = 0
        for right, val in enumerate(nums):
            odds += val & 1
            while odds > k:
                odds -= nums[left] & 1
                left += 1
            ans += right - left + 1
        return ans
