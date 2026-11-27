class Solution:
    def shortestSubarraySumK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = n + 1
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s == k and j - i + 1 < ans:
                    ans = j - i + 1
        return ans if ans <= n else -1
