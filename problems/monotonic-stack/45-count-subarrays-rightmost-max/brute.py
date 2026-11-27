class Solution:
    def countSubarraysRightmostMax(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for r in range(n):
            last = nums[r]
            for l in range(r, -1, -1):
                if nums[l] > last:
                    break
                ans += 1
        return ans
