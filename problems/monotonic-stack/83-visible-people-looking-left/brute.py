class Solution:
    def canSeePersonsLeft(self, heights: List[int]) -> List[int]:
        n = len(heights)
        res = [0] * n
        for i in range(n):
            hi = heights[i]
            max_mid = -1
            cnt = 0
            for j in range(i - 1, -1, -1):
                hj = heights[j]
                if max_mid < hi and max_mid < hj:
                    cnt += 1
                if hj > max_mid:
                    max_mid = hj
                if max_mid >= hi:
                    break
            res[i] = cnt
        return res
