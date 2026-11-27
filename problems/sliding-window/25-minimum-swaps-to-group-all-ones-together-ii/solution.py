class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        n = len(nums)
        k = sum(nums)
        if k <= 1 or k == n:
            return 0
        ones = sum(nums[:k])
        max_ones = ones
        for i in range(k, n + k - 1):
            ones += nums[i % n] - nums[(i - k) % n]
            if ones > max_ones:
                max_ones = ones
        return k - max_ones
