class Solution:
    def maximumRemovals(self, s: str, p: str, removable: List[int]) -> int:
        n, m, r = len(s), len(p), len(removable)
        rank = [r + 1] * n
        for idx, pos in enumerate(removable):
            rank[pos] = idx

        lo, hi = 0, r
        while lo < hi:
            mid = (lo + hi + 1) // 2
            j = 0
            for i in range(n):
                if rank[i] >= mid and s[i] == p[j]:
                    j += 1
                    if j == m:
                        break
            if j == m:
                lo = mid
            else:
                hi = mid - 1
        return lo
