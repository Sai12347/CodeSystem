class Solution:
    def longestZeroSumSubarray(self, nums: List[int]) -> int:
        first = {0: -1}
        pref = 0
        ans = 0
        for i, x in enumerate(nums):
            pref += x
            if pref in first:
                length = i - first[pref]
                if length > ans:
                    ans = length
            else:
                first[pref] = i
        return ans
