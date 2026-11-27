class Solution:
    def maximumBobPoints(self, numArrows: int, aliceArrows: List[int]) -> int:
        best = 0
        for mask in range(1 << 11):
            arrows = 0
            pts = 0
            for k in range(1, 12):
                if (mask >> (k - 1)) & 1:
                    arrows += aliceArrows[k] + 1
                    pts += k
            if arrows <= numArrows and pts > best:
                best = pts
        return best
