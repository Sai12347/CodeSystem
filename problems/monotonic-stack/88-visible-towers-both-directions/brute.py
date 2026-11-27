class Solution:
    def visibleTowers(self, heights: List[int]) -> List[int]:
        n = len(heights)
        res = [0] * n
        for i in range(n):
            hi = heights[i]
            max_mid = -1
            for j in range(i + 1, n):
                hj = heights[j]
                if max_mid < hi and max_mid < hj:
                    res[i] += 1
                    res[j] += 1
                if hj > max_mid:
                    max_mid = hj
                if max_mid >= hi:
                    break
        return res
