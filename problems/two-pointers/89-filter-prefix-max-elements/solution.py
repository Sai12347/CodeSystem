class Solution:
    def filterPrefixMaxima(self, nums: List[int]) -> List[int]:
        write = 0
        for x in nums:
            if write == 0 or x >= nums[write - 1]:
                nums[write] = x
                write += 1
        return nums[:write]
