class Solution:
    def previousGreaterElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        for i in range(n):
            v = nums[i]
            for j in range(i - 1, -1, -1):
                if nums[j] > v:
                    res[i] = nums[j]
                    break
        return res
