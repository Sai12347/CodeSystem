class Solution:
    def maxOfWindowMinimums(self, nums: List[int], k: int) -> int:
        return max(min(nums[i : i + k]) for i in range(len(nums) - k + 1))
