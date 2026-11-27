class Solution:
    def countColorTriplets(self, nums: List[int]) -> int:
        c0 = c01 = c012 = 0
        for x in nums:
            if x == 0:
                c0 += 1
            elif x == 1:
                c01 += c0
            else:
                c012 += c01
        return c012
