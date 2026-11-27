class Solution:
    def sumKLargest(self, nums: List[int], k: int) -> int:
        return sum(sorted(nums, reverse=True)[:k])
