class Solution:
    def kthSmallestBounded(self, nums: List[int], k: int) -> int:
        return sorted(nums)[k - 1]
