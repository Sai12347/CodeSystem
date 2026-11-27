class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n <= 400:
            return [sum(1 for y in nums if y < x) for x in nums]
        s = sorted(nums)
        return [bisect.bisect_left(s, x) for x in nums]
