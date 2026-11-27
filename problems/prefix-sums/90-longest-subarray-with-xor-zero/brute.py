class Solution:
    def longestZeroXorSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            x = 0
            for j in range(i, n):
                x ^= nums[j]
                if x == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans
