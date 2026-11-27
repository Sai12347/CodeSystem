class Solution:
    def findRadius(self, houses: List[int], heaters: List[int]) -> int:
        houses.sort()
        heaters.sort()
        j = 0
        m = len(heaters)
        radius = 0
        for h in houses:
            while j + 1 < m and abs(heaters[j + 1] - h) <= abs(heaters[j] - h):
                j += 1
            dist = abs(heaters[j] - h)
            if dist > radius:
                radius = dist
        return radius
