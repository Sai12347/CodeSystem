class Solution:
    def alternatingSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        best = -1
        i = 0
        while i < n - 1:
            if nums[i + 1] - nums[i] != 1:
                i += 1
                continue
            j = i + 2
            while j < n and nums[j] == nums[j - 2]:
                j += 1
            if j - i > best:
                best = j - i
            i = j - 1
        return best
