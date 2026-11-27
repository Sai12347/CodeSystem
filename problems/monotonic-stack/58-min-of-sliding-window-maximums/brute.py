class Solution:
    def minOfWindowMaximums(self, nums: List[int], k: int) -> int:
        return min(max(nums[i : i + k]) for i in range(len(nums) - k + 1))
