class Solution:
    def kthSmallest(self, mat: List[List[int]], k: int) -> int:
        m, n = len(mat), len(mat[0])
        lo = sum(row[0] for row in mat)
        hi = sum(row[-1] for row in mat)
        base = lo

        def count_le(limit_sum: int) -> int:
            def dfs(r: int, cur: int, rem: int) -> int:
                if r == m:
                    return 1
                total = dfs(r + 1, cur, rem)
                if total >= rem:
                    return rem
                row = mat[r]
                base_r = row[0]
                for c in range(1, n):
                    nxt = cur + row[c] - base_r
                    if nxt > limit_sum:
                        break
                    total += dfs(r + 1, nxt, rem - total)
                    if total >= rem:
                        return rem
                return total

            return dfs(0, base, k)

        while lo < hi:
            mid = (lo + hi) // 2
            if count_le(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
