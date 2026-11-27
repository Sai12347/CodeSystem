class Solution:
    def countWindowsFirstIsMax(self, nums: List[int], k: int) -> int:
        return sum(1 for l in range(len(nums) - k + 1) if nums[l] == max(nums[l : l + k]))
