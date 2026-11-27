class Solution:
    def smallestK(self, nums: List[int], k: int) -> List[int]:
        return sorted(nums)[:k]
