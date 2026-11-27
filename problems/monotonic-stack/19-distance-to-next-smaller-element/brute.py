class Solution:
    def distanceToNextSmaller(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        for i in range(n):
            v = nums[i]
            for j in range(i + 1, n):
                if nums[j] < v:
                    res[i] = j - i
                    break
        return res
