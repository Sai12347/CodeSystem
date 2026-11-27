class Solution:
    def countInRange(self, nums: List[int], low: int, high: int) -> int:
        return sum(1 for x in nums if low <= x <= high)
