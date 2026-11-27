class Solution:
    def countMonotonicPops(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 600:
            return sum(1 for i in range(n) if any(nums[j] > nums[i] for j in range(i + 1, n)))
        pops = 0
        suf_max = -10**18
        for i in range(n - 1, -1, -1):
            if nums[i] < suf_max:
                pops += 1
            else:
                suf_max = nums[i]
        return pops
