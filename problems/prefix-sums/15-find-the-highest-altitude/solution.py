class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        alt = 0
        best = 0
        for g in gain:
            alt += g
            if alt > best:
                best = alt
        return best
