class Solution:
    def maxPerformance(self, n: int, speed: List[int], efficiency: List[int], k: int) -> int:
        MOD = 10**9 + 7
        best = 0
        for i in range(n):
            eff = efficiency[i]
            others = sorted((speed[j] for j in range(n) if j != i and efficiency[j] >= eff), reverse=True)
            total_speed = speed[i] + sum(others[: k - 1])
            perf = total_speed * eff
            if perf > best:
                best = perf
        return best % MOD
