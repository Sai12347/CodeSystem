class Solution:
    def findMedian(self, nums: List[int]) -> float:
        s = sorted(nums)
        n = len(s)
        if n % 2 == 1:
            return float(s[n // 2])
        return (s[n // 2 - 1] + s[n // 2]) / 2.0
