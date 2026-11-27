class Solution:
    def nextSmallerCircular(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        for i in range(n):
            v = nums[i]
            for step in range(1, n):
                c = nums[(i + step) % n]
                if c < v:
                    res[i] = c
                    break
        return res
