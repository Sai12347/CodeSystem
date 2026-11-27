class Solution:
    def removeWithGreaterToRight(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n <= 600:
            return [nums[i] for i in range(n) if all(nums[j] <= nums[i] for j in range(i + 1, n))]
        res = []
        suf_max = -10**18
        for i in range(n - 1, -1, -1):
            if nums[i] >= suf_max:
                res.append(nums[i])
                suf_max = nums[i]
        res.reverse()
        return res
