class Solution:
    def longestSubarrayAtMostTwoDistinct(self, nums: List[int]) -> int:
        freq = {}
        left = 0
        best = 0
        for right, val in enumerate(nums):
            freq[val] = freq.get(val, 0) + 1
            while len(freq) > 2:
                lv = nums[left]
                freq[lv] -= 1
                if freq[lv] == 0:
                    del freq[lv]
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best
