class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        def can_cut(intervals: List[tuple]) -> bool:
            intervals.sort()
            cuts = 0
            max_end = intervals[0][1]
            for s, e in intervals[1:]:
                if s >= max_end:
                    cuts += 1
                    if cuts >= 2:
                        return True
                if e > max_end:
                    max_end = e
            return False

        xs = [(r[0], r[2]) for r in rectangles]
        if can_cut(xs):
            return True
        ys = [(r[1], r[3]) for r in rectangles]
        return can_cut(ys)
