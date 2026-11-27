class Solution:
    def shortestSubarrayRangeAtLeastK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        best = n + 1
        for l in range(n):
            mn = mx = nums[l]
            for r in range(l, n):
                v = nums[r]
                if v < mn:
                    mn = v
                if v > mx:
                    mx = v
                if mx - mn >= k:
                    if r - l + 1 < best:
                        best = r - l + 1
                    break
        return best if best <= n else -1
