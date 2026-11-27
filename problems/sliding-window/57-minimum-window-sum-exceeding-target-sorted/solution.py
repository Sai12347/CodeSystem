class Solution:
    def minSubArrayLenStrictlyGreater(self, nums: List[int], target: int) -> int:
        n = len(nums)
        left = 0
        window_sum = 0
        best = n + 1
        for right, val in enumerate(nums):
            window_sum += val
            while window_sum > target:
                cur = right - left + 1
                if cur < best:
                    best = cur
                window_sum -= nums[left]
                left += 1
        return best if best <= n else 0
