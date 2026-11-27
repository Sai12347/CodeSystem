class Solution:
    def maxAbsoluteSum(self, nums: List[int]) -> int:
        pref = 0
        min_p = 0
        max_p = 0
        for x in nums:
            pref += x
            if pref < min_p:
                min_p = pref
            if pref > max_p:
                max_p = pref
        return max_p - min_p
