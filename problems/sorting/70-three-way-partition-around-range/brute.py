class Solution:
    def threeWayPartition(self, nums: List[int], low: int, high: int) -> List[int]:
        return sorted(nums, key=lambda x: 0 if x < low else (1 if x <= high else 2))
