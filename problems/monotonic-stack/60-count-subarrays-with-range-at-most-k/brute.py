class Solution:
    def countSubarraysRangeAtMostK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        for l in range(n):
            mn = mx = nums[l]
            for r in range(l, n):
                v = nums[r]
                if v < mn:
                    mn = v
                if v > mx:
                    mx = v
                if mx - mn > k:
                    break
                ans += 1
        return ans
