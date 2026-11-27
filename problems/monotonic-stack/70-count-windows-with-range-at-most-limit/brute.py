class Solution:
    def countFixedWindowsWithinLimit(self, nums: List[int], k: int, limit: int) -> int:
        return sum(
            1
            for l in range(len(nums) - k + 1)
            if max(nums[l : l + k]) - min(nums[l : l + k]) <= limit
        )
