class Solution:
    def canSortWithOneSwap(self, nums: List[int]) -> bool:
        s = sorted(nums)
        diff = 0
        for a, b in zip(nums, s):
            if a != b:
                diff += 1
                if diff > 2:
                    return False
        return True
