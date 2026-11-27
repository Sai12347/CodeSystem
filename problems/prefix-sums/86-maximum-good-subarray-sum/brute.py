class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        best = None
        for i in range(n):
            s = nums[i]
            for j in range(i + 1, n):
                s += nums[j]
                if abs(nums[i] - nums[j]) == k:
                    if best is None or s > best:
                        best = s
        return best if best is not None else 0
