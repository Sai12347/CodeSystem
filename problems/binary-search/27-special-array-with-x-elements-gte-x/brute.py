class Solution:
    def specialArray(self, nums: List[int]) -> int:
        n = len(nums)
        for x in range(n + 1):
            if sum(1 for v in nums if v >= x) == x:
                return x
        return -1
