class Solution:
    def interleaveQueue(self, nums: List[int]) -> List[int]:
        n = len(nums) // 2
        res = []
        for i in range(n):
            res.append(nums[i])
            res.append(nums[i + n])
        return res
