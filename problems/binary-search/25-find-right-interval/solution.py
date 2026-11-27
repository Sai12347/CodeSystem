class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        n = len(intervals)
        starts = sorted((intervals[i][0], i) for i in range(n))
        keys = [s for s, _ in starts]
        ans = [-1] * n
        for i, (_, end) in enumerate(intervals):
            pos = bisect.bisect_left(keys, end)
            if pos < n:
                ans[i] = starts[pos][1]
        return ans
