class Solution:
    def countHistogramRectangles(self, heights: List[int]) -> int:
        n = len(heights)
        ans = 0
        for l in range(n):
            mn = heights[l]
            for r in range(l, n):
                if heights[r] < mn:
                    mn = heights[r]
                ans += mn * (mn + 1) // 2
        return ans
