class Solution:
    def countSubarraysAtMostKExceeding(self, nums: List[int], threshold: int, k: int) -> int:
        left = 0
        exceed = 0
        ans = 0
        for right, val in enumerate(nums):
            if val > threshold:
                exceed += 1
            while exceed > k:
                if nums[left] > threshold:
                    exceed -= 1
                left += 1
            ans += right - left + 1
        return ans
