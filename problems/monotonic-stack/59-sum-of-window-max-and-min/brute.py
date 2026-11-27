class Solution:
    def sumWindowMaxMin(self, nums: List[int], k: int) -> int:
        return sum(max(nums[i : i + k]) + min(nums[i : i + k]) for i in range(len(nums) - k + 1))
