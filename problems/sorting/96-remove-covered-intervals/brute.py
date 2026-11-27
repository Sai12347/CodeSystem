class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        n = len(intervals)
        if n <= 400:
            rem = 0
            for i in range(n):
                covered = False
                for j in range(n):
                    if i != j and intervals[j][0] <= intervals[i][0] and intervals[i][1] <= intervals[j][1]:
                        covered = True
                        break
                if not covered:
                    rem += 1
            return rem
        arr = sorted(intervals, key=lambda x: (x[0], -x[1]))
        stack = []
        for l, r in arr:
            if not stack or r > stack[-1][1]:
                stack.append((l, r))
        return len(stack)
