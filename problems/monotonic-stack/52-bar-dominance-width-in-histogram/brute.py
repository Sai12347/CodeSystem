class Solution:
    def maxBarWidths(self, heights: List[int]) -> List[int]:
        n = len(heights)
        res = [0] * n
        for i in range(n):
            h = heights[i]
            l = i
            while l >= 0 and heights[l] >= h:
                l -= 1
            r = i
            while r < n and heights[r] >= h:
                r += 1
            res[i] = r - l - 1
        return res
