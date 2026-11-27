class Solution:
    def countPairsLessThanTarget(self, nums: List[int], target: int) -> int:
        s = sorted(nums)
        ans = 0
        for i, x in enumerate(s):
            j = bisect.bisect_left(s, target - x, i + 1)
            ans += j - (i + 1)
        return ans
