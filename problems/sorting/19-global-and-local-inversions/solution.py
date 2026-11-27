class Solution:
    def isIdealPermutation(self, nums: List[int]) -> bool:
        for i, v in enumerate(nums):
            if abs(v - i) > 1:
                return False
        return True
