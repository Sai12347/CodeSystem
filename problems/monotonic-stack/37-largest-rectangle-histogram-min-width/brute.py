class Solution:
    def largestRectangleMinWidth(self, heights: List[int], minWidth: int) -> int:
        n = len(heights)
        best = 0
        for i in range(n):
            mn = heights[i]
            for j in range(i, n):
                if heights[j] < mn:
                    mn = heights[j]
                w = j - i + 1
                if w >= minWidth:
                    area = mn * w
                    if area > best:
                        best = area
        return best
