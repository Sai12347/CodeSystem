class Solution:
    def largestRectangleWithCap(self, heights: List[int], maxHeight: int) -> int:
        n = len(heights)
        best = 0
        for l in range(n):
            mn = maxHeight
            for r in range(l, n):
                if heights[r] < mn:
                    mn = heights[r]
                if mn == 0:
                    break
                area = mn * (r - l + 1)
                if area > best:
                    best = area
        return best
