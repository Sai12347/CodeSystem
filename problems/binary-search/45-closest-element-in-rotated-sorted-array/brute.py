class Solution:
    def closestInRotated(self, nums: List[int], target: int) -> int:
        return min(nums, key=lambda x: (abs(x - target), x))
