class Solution:
    def constrainedSubsetSum(self, nums: List[int], k: int) -> int:
        from collections import deque
        n = len(nums)
        dp = [0] * n
        q = deque()
        ans = nums[0]
        for i in range(n):
            if q and q[0] < i - k:
                q.popleft()
            max_prev = dp[q[0]] if q else 0
            dp[i] = nums[i] + max(0, max_prev)
            ans = max(ans, dp[i])
            while q and dp[q[-1]] <= dp[i]:
                q.pop()
            q.append(i)
        return ans
