class Solution:
    def findMissingInRotated(self, nums: List[int]) -> int:
        mn, mx = min(nums), max(nums)
        return (mn + mx) * (len(nums) + 1) // 2 - sum(nums)
