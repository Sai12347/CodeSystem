class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        xs = sorted(p[0] for p in points)
        best = 0
        for i in range(1, len(xs)):
            gap = xs[i] - xs[i - 1]
            if gap > best:
                best = gap
        return best
