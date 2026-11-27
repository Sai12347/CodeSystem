class Solution:
    def circularDistanceToNextGreater(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        for i in range(n):
            v = nums[i]
            for step in range(1, n):
                if nums[(i + step) % n] > v:
                    res[i] = step
                    break
        return res
