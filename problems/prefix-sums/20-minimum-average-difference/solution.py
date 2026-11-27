class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        best_diff = 10**30
        best_idx = 0
        for i, x in enumerate(nums):
            left += x
            left_avg = left // (i + 1)
            right_cnt = n - i - 1
            right_avg = (total - left) // right_cnt if right_cnt > 0 else 0
            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_idx = i
        return best_idx
