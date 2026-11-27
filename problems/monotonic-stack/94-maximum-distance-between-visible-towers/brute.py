class Solution:
    def maxVisibleDistance(self, heights: List[int]) -> int:
        n = len(heights)
        ans = 1
        for i in range(n):
            hi = heights[i]
            max_mid = -1
            for j in range(i + 1, n):
                hj = heights[j]
                if max_mid < hi and max_mid < hj:
                    if j - i > ans:
                        ans = j - i
                if hj > max_mid:
                    max_mid = hj
                if max_mid >= hi:
                    break
        return ans
