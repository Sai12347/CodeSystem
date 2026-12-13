class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        pos = sorted(position)
        lo, hi = 1, (pos[-1] - pos[0]) // (m - 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            placed = 1
            last = pos[0]
            for x in pos[1:]:
                if x - last >= mid:
                    placed += 1
                    last = x
                    if placed == m:
                        break
            if placed >= m:
                lo = mid
            else:
                hi = mid - 1
        return lo
