class Solution:
    def longestSubarrayMinArea(self, heights: List[int], target: int) -> int:
        n = len(heights)
        best = 0
        for l in range(n):
            mn = heights[l]
            for r in range(l, n):
                if heights[r] < mn:
                    mn = heights[r]
                if mn == 0:
                    break
                length = r - l + 1
                if mn * length >= target and length > best:
                    best = length
        return best
