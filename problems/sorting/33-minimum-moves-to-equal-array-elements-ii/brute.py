class Solution:
    def minMoves2(self, nums: List[int]) -> int:
        s = sorted(nums)
        m = s[len(s) // 2]
        return sum(abs(x - m) for x in s)
