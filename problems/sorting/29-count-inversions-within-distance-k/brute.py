class Solution:
    def countBoundedInversions(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            lim = min(n, i + k + 1)
            for j in range(i + 1, lim):
                if a > nums[j]:
                    ans += 1
        return ans
