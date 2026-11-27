class Solution:
    def keepNoSmallerToLeft(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n <= 600:
            return [nums[i] for i in range(n) if all(nums[j] >= nums[i] for j in range(i))]
        res = []
        mn = 10**18
        for x in nums:
            if x <= mn:
                res.append(x)
                mn = x
        return res
