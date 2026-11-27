class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:
        banned = {(r, c) for r, c in mines}
        dp = [[n] * n for _ in range(n)]
        for r in range(n):
            cnt = 0
            for c in range(n):
                cnt = 0 if (r, c) in banned else cnt + 1
                dp[r][c] = cnt
            cnt = 0
            for c in range(n - 1, -1, -1):
                cnt = 0 if (r, c) in banned else cnt + 1
                if cnt < dp[r][c]:
                    dp[r][c] = cnt
        ans = 0
        for c in range(n):
            cnt = 0
            for r in range(n):
                cnt = 0 if (r, c) in banned else cnt + 1
                if cnt < dp[r][c]:
                    dp[r][c] = cnt
            cnt = 0
            for r in range(n - 1, -1, -1):
                cnt = 0 if (r, c) in banned else cnt + 1
                if cnt < dp[r][c]:
                    dp[r][c] = cnt
                if dp[r][c] > ans:
                    ans = dp[r][c]
        return ans
