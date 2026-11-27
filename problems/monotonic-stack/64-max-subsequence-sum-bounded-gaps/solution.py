class Solution:
    def maxBoundedGapSubsequence(self, nums: List[int], minGap: int, maxGap: int) -> int:
        n = len(nums)
        dp = [0] * n
        dq: deque[int] = deque()
        best = -10**30
        for i in range(n):
            add = i - minGap
            if add >= 0:
                while dq and dp[dq[-1]] <= dp[add]:
                    dq.pop()
                dq.append(add)
            while dq and dq[0] < i - maxGap:
                dq.popleft()
            prev_best = dp[dq[0]] if dq and dp[dq[0]] > 0 else 0
            dp[i] = nums[i] + prev_best
            if dp[i] > best:
                best = dp[i]
        return best
