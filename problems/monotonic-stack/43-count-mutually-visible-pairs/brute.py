class Solution:
    def countMutuallyVisiblePairs(self, heights: List[int]) -> int:
        n = len(heights)
        ans = 0
        for i in range(n):
            mx = None
            for j in range(i + 1, n):
                if mx is None or mx < min(heights[i], heights[j]):
                    ans += 1
                if mx is None or heights[j] > mx:
                    mx = heights[j]
        return ans
