class Solution:
    def medianOfRotated(self, nums: List[int]) -> float:
        s = sorted(nums)
        n = len(s)
        return float(s[n // 2]) if n % 2 == 1 else (s[n // 2 - 1] + s[n // 2]) / 2.0
