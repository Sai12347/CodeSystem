class Solution:
    def countCombinationsAtMostK(self, candidates: List[int], target: int, k: int) -> int:
        dp = [[0] * (target + 1) for _ in range(k + 1)]
        dp[0][0] = 1
        for num in candidates:
            if num > target:
                continue
            for c in range(1, k + 1):
                prev = dp[c - 1]
                cur = dp[c]
                for s in range(num, target + 1):
                    cur[s] += prev[s - num]
        return sum(dp[c][target] for c in range(k + 1))
