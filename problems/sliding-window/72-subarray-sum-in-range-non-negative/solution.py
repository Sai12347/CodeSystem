class Solution:
    def countSubarraysSumInRange(self, nums: List[int], low: int, high: int) -> int:
        def at_most(limit: int) -> int:
            if limit < 0:
                return 0
            left = 0
            window_sum = 0
            total = 0
            for right, val in enumerate(nums):
                window_sum += val
                while window_sum > limit:
                    window_sum -= nums[left]
                    left += 1
                total += right - left + 1
            return total

        return at_most(high) - at_most(low - 1)
