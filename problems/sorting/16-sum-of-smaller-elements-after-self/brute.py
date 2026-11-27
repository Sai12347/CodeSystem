class Solution:
    def sumSmallerAfterSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n
        for i in range(n):
            v = nums[i]
            s = 0
            for j in range(i + 1, n):
                if nums[j] < v:
                    s += nums[j]
            ans[i] = s
        return ans
