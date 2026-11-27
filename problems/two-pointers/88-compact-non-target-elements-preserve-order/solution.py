class Solution:
    def removeRangeValues(self, nums: List[int], low: int, high: int) -> List[int]:
        write = 0
        for x in nums:
            if x < low or x > high:
                nums[write] = x
                write += 1
        return nums[:write]
