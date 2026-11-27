class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        s = sorted(nums)
        return sum(s[0::2])
