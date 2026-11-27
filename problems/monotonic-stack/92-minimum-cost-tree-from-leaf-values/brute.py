class Solution:
    def mctFromLeafValues(self, arr: List[int]) -> int:
        n = len(arr)
        if n <= 35:
            mx = [[0] * n for _ in range(n)]
            for i in range(n):
                cur = arr[i]
                for j in range(i, n):
                    if arr[j] > cur:
                        cur = arr[j]
                    mx[i][j] = cur
            dp = [[0] * n for _ in range(n)]
            for length in range(2, n + 1):
                for i in range(n - length + 1):
                    j = i + length - 1
                    best = 10**18
                    for k in range(i, j):
                        cost = dp[i][k] + dp[k + 1][j] + mx[i][k] * mx[k + 1][j]
                        if cost < best:
                            best = cost
                    dp[i][j] = best
            return dp[0][n - 1]
        # Independent O(n^2) greedy elimination of global minimum
        a = list(arr)
        total = 0
        while len(a) > 1:
            idx = min(range(len(a)), key=lambda i: a[i])
            if idx == 0:
                total += a[0] * a[1]
            elif idx == len(a) - 1:
                total += a[-1] * a[-2]
            else:
                total += a[idx] * min(a[idx - 1], a[idx + 1])
            a.pop(idx)
        return total
