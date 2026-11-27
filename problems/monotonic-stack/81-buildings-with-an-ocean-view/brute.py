class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        n = len(heights)
        if n <= 600:
            return [i for i in range(n) if all(heights[i] > heights[j] for j in range(i + 1, n))]
        res = []
        max_r = -1
        for i in range(n - 1, -1, -1):
            if heights[i] > max_r:
                res.append(i)
                max_r = heights[i]
        res.reverse()
        return res
