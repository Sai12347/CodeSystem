class Solution:
    def slidingWindowRange(self, nums: List[int], k: int) -> List[int]:
        return [max(nums[i : i + k]) - min(nums[i : i + k]) for i in range(len(nums) - k + 1)]
