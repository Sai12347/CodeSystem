class Solution:
    def isMajorityElement(self, nums: List[int], target: int) -> bool:
        n = len(nums)
        first = bisect.bisect_left(nums, target)
        idx = first + n // 2
        return idx < n and nums[idx] == target
