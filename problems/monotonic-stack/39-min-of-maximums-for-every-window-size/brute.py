class Solution:
    def minOfMaximums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [10**18] * n
        for i in range(n):
            mx = nums[i]
            for j in range(i, n):
                if nums[j] > mx:
                    mx = nums[j]
                idx = j - i
                if mx < res[idx]:
                    res[idx] = mx
        return res
