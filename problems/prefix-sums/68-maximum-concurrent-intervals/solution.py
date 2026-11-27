class Solution:
    def maxConcurrentIntervals(self, intervals: List[List[int]]) -> int:
        events = defaultdict(int)
        for s, e in intervals:
            events[s] += 1
            events[e] -= 1
        cur = 0
        best = 0
        for t in sorted(events):
            cur += events[t]
            if cur > best:
                best = cur
        return best
