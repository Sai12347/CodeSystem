class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        n = len(intervals)
        ans = [-1] * n
        for i in range(n):
            end = intervals[i][1]
            best_s = None
            best_j = -1
            for j in range(n):
                if intervals[j][0] >= end:
                    if best_s is None or intervals[j][0] < best_s:
                        best_s = intervals[j][0]
                        best_j = j
            ans[i] = best_j
        return ans
