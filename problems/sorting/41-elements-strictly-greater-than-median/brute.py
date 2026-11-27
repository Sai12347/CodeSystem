class Solution:
    def greaterThanMedian(self, nums: List[int]) -> List[int]:
        s = sorted(nums)
        m = s[(len(s) - 1) // 2]
        return [x for x in s if x > m]
