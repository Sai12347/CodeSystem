class Solution:
    def countBishops(self, n: int, k: int) -> int:
        if k == 0:
            return 1
        if k > 2 * n - 1:
            return 0

        even_lens = sorted(d + 1 if d < n else 2 * n - 1 - d for d in range(0, 2 * n - 1, 2))
        odd_lens = sorted(d + 1 if d < n else 2 * n - 1 - d for d in range(1, 2 * n - 1, 2))

        def solve_color(lens: list[int]) -> list[int]:
            dp = [0] * (k + 1)
            dp[0] = 1
            for L in lens:
                for j in range(min(k, L), 0, -1):
                    dp[j] += dp[j - 1] * (L - j + 1)
            return dp

        dp_e = solve_color(even_lens)
        dp_o = solve_color(odd_lens)
        return sum(dp_e[j] * dp_o[k - j] for j in range(k + 1))
