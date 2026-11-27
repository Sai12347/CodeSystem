class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        if k == 0:
            return list(nums)
        ans = [-1] * n
        win = 2 * k + 1
        if win > n:
            return ans
        window_sum = sum(nums[:win])
        ans[k] = window_sum // win
        for i in range(win, n):
            window_sum += nums[i] - nums[i - win]
            ans[i - k] = window_sum // win
        return ans
