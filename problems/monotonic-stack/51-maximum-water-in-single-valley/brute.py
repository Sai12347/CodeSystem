class Solution:
    def maxWaterSingleValley(self, height: List[int]) -> int:
        n = len(height)
        best = 0
        cur = 0
        for i in range(n):
            lmax = max(height[: i + 1])
            rmax = max(height[i:])
            w = min(lmax, rmax) - height[i]
            if w > 0:
                cur += w
                if cur > best:
                    best = cur
            else:
                cur = 0
        return best
