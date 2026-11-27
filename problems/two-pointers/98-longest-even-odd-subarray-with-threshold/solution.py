class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        n = len(nums)
        best = 0
        i = 0
        while i < n:
            if nums[i] > threshold or (nums[i] & 1) != 0:
                i += 1
                continue
            j = i + 1
            while j < n and nums[j] <= threshold and (nums[j] & 1) != (nums[j - 1] & 1):
                j += 1
            if j - i > best:
                best = j - i
            i = j
        return best
