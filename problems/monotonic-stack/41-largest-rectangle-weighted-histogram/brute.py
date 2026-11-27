class Solution:
    def largestWeightedRectangle(self, heights: List[int], widths: List[int]) -> int:
        n = len(heights)
        best = 0
        for i in range(n):
            mn = heights[i]
            w_sum = 0
            for j in range(i, n):
                if heights[j] < mn:
                    mn = heights[j]
                w_sum += widths[j]
                area = mn * w_sum
                if area > best:
                    best = area
        return best
