class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        freq: dict[int, int] = {}
        window_sum = 0
        best = 0
        for i, val in enumerate(nums):
            window_sum += val
            freq[val] = freq.get(val, 0) + 1
            if i >= k:
                out = nums[i - k]
                window_sum -= out
                freq[out] -= 1
                if freq[out] == 0:
                    del freq[out]
            if i >= k - 1 and len(freq) == k and window_sum > best:
                best = window_sum
        return best
