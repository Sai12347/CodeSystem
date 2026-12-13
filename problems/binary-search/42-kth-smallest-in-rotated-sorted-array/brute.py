class Solution:
    def kthSmallest(self, nums: List[int], k: int) -> int:
        return sorted(nums)[k - 1]
