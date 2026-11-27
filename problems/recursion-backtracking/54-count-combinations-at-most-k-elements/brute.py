class Solution:
    def countCombinationsAtMostK(self, candidates: List[int], target: int, k: int) -> int:
        cands = sorted(candidates)
        n = len(cands)

        def dfs(idx: int, rem: int, left: int) -> int:
            if rem == 0:
                return 1
            if left == 0 or idx == n or cands[idx] > rem:
                return 0
            ways = 0
            for i in range(idx, n):
                v = cands[i]
                if v > rem:
                    break
                if v * left < rem and i == n - 1:
                    break
                ways += dfs(i, rem - v, left - 1)
            return ways

        return dfs(0, target, k)
