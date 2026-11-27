class Solution:
    def largestRectangleMaxWidth(self, heights: List[int], maxWidth: int) -> int:
        n = len(heights)
        best = 0
        for i in range(n):
            mn = heights[i]
            lim = min(n, i + maxWidth)
            for j in range(i, lim):
                if heights[j] < mn:
                    mn = heights[j]
                area = mn * (j - i + 1)
                if area > best:
                    best = area
        return best
