class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        arr = sorted(intervals, key=lambda x: (x[0], -x[1]))
        remaining = 0
        max_r = -1
        for _, r in arr:
            if r > max_r:
                remaining += 1
                max_r = r
        return remaining
