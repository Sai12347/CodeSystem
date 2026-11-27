class Solution:
    def minSumOfLengths(self, arr: List[int], target: int) -> int:
        n = len(arr)
        INF = n + 1
        best_before = [INF] * n
        seen = {0: -1}
        pref = 0
        ans = INF
        for i, x in enumerate(arr):
            pref += x
            cur_best = best_before[i - 1] if i > 0 else INF
            need = pref - target
            if need in seen:
                prev = seen[need]
                length = i - prev
                if prev >= 0 and best_before[prev] < INF:
                    cand = length + best_before[prev]
                    if cand < ans:
                        ans = cand
                if length < cur_best:
                    cur_best = length
            best_before[i] = cur_best
            seen[pref] = i
        return ans if ans < INF else -1
