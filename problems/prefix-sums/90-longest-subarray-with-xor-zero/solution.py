class Solution:
    def longestZeroXorSubarray(self, nums: List[int]) -> int:
        first = {0: -1}
        px = 0
        ans = 0
        for i, x in enumerate(nums):
            px ^= x
            if px in first:
                length = i - first[px]
                if length > ans:
                    ans = length
            else:
                first[px] = i
        return ans
