class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        l = 0
        window_sum = 0
        best = 1
        for r, val in enumerate(nums):
            window_sum += val
            while val * (r - l + 1) - window_sum > k:
                window_sum -= nums[l]
                l += 1
            if r - l + 1 > best:
                best = r - l + 1
        return best
