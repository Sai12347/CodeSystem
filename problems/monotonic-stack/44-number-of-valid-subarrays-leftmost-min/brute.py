class Solution:
    def validSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for l in range(n):
            first = nums[l]
            for r in range(l, n):
                if nums[r] < first:
                    break
                ans += 1
        return ans
