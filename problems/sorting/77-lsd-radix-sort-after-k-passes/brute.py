class Solution:
    def lsdRadixSortPasses(self, nums: List[int], k: int) -> List[int]:
        mod = 10 ** k
        return sorted(nums, key=lambda x: x % mod)
