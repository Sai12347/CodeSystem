class Solution:
    def largestValidSubarray(self, nums: List[int], threshold: int) -> int:
        n = len(nums)
        best = -1
        for i in range(n):
            mn = nums[i]
            for j in range(i, n):
                if nums[j] < mn:
                    mn = nums[j]
                w = j - i + 1
                if mn * w > threshold and w > best:
                    best = w
        return best
