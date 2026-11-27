class Solution:
    def countPalindromePartitions(self, s: str) -> int:
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            for j in range(i):
                sub = s[j:i]
                if sub == sub[::-1]:
                    dp[i] += dp[j]
        return dp[n]
