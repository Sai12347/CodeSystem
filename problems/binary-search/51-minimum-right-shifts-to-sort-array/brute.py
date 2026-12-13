class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        n = len(nums)
        s = sorted(nums)
        p = nums.index(s[0])
        if nums[p:] + nums[:p] == s:
            return (n - p) % n
        return -1
