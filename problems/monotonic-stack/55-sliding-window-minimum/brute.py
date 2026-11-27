class Solution:
    def minSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        return [min(nums[i : i + k]) for i in range(len(nums) - k + 1)]
