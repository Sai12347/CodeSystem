class Solution:
    def isCovered(self, ranges: List[List[int]], left: int, right: int) -> bool:
        diff = [0] * 1002
        for s, e in ranges:
            diff[s] += 1
            diff[e + 1] -= 1
        cur = 0
        for x in range(1, right + 1):
            cur += diff[x]
            if x >= left and cur <= 0:
                return False
        return True
