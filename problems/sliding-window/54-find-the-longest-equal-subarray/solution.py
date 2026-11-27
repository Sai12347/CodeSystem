class Solution:
    def longestEqualSubarray(self, nums: List[int], k: int) -> int:
        freq = defaultdict(int)
        left = 0
        max_freq = 0
        for right, val in enumerate(nums):
            freq[val] += 1
            if freq[val] > max_freq:
                max_freq = freq[val]
            if (right - left + 1) - max_freq > k:
                freq[nums[left]] -= 1
                left += 1
        return max_freq
