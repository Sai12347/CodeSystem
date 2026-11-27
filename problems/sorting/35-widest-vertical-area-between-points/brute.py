class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        xs = sorted(set(p[0] for p in points))
        if len(xs) < 2:
            return 0
        return max(xs[i] - xs[i - 1] for i in range(1, len(xs)))
