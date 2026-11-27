class Solution:
    def countSubarraysWithAverageK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s == k * (j - i + 1):
                    ans += 1
        return ans
