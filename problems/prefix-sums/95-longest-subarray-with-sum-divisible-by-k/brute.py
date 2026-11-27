class Solution:
    def longestSubarrayDivByK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s % k == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans
