class Solution:
    def maximumCount(self, nums: List[int]) -> int:
        neg = sum(1 for x in nums if x < 0)
        pos = sum(1 for x in nums if x > 0)
        return max(neg, pos)
