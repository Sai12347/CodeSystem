class Solution:
    def shortestDominanceSpan(self, heights: List[int]) -> List[int]:
        n = len(heights)
        res = [0] * n
        for i in range(n):
            h = heights[i]
            l = i
            while l > 0 and heights[l - 1] >= h:
                l -= 1
            r = i
            while r + 1 < n and heights[r + 1] >= h:
                r += 1
            res[i] = r - l + 1
        return res
