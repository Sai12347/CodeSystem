class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        freq = defaultdict(int)
        left = 0
        best = 0
        for right, val in enumerate(nums):
            freq[val] += 1
            while freq[val] > k:
                freq[nums[left]] -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best
