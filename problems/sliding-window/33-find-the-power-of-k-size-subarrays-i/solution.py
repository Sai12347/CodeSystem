class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        ans = [-1] * (n - k + 1)
        consec = 0
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1] + 1:
                consec += 1
            else:
                consec = 1
            if i >= k - 1 and consec >= k:
                ans[i - k + 1] = nums[i]
        return ans
