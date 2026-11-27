class Solution:
    def maxAfterRangeAdditions(self, n: int, updates: List[List[int]]) -> int:
        diff = [0] * (n + 1)
        for l, r, val in updates:
            diff[l] += val
            diff[r + 1] -= val
        cur = 0
        best = None
        for i in range(n):
            cur += diff[i]
            if best is None or cur > best:
                best = cur
        return best
