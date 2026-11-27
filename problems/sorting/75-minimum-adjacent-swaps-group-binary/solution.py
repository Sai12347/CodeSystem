class Solution:
    def minAdjacentSwapsBinary(self, nums: List[int]) -> int:
        ones = 0
        zeros = 0
        swaps_0_first = 0
        swaps_1_first = 0
        for x in nums:
            if x == 0:
                swaps_0_first += ones
                zeros += 1
            else:
                swaps_1_first += zeros
                ones += 1
        return min(swaps_0_first, swaps_1_first)
