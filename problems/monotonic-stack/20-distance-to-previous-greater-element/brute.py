class Solution:
    def distanceToPreviousGreater(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        for i in range(n):
            v = nums[i]
            for j in range(i - 1, -1, -1):
                if nums[j] > v:
                    res[i] = i - j
                    break
        return res
