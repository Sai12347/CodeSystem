class Solution:
    def maxWaterSingleValley(self, height: List[int]) -> int:
        n = len(height)
        if n < 3:
            return 0
        right_max = [0] * n
        right_max[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = height[i] if height[i] > right_max[i + 1] else right_max[i + 1]
        left_max = 0
        best = 0
        cur = 0
        for i in range(n):
            h = height[i]
            if h > left_max:
                left_max = h
            bound = left_max if left_max < right_max[i] else right_max[i]
            w = bound - h
            if w > 0:
                cur += w
                if cur > best:
                    best = cur
            else:
                cur = 0
        return best
