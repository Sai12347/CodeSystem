class Solution:
    def findSunriseBuildings(self, heights: List[int]) -> List[int]:
        n = len(heights)
        if n <= 600:
            return [i for i in range(n) if all(heights[i] > heights[j] for j in range(i))]
        res = []
        best = -1
        for i, h in enumerate(heights):
            if h > best:
                res.append(i)
                best = h
        return res
