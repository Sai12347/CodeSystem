class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        diff = defaultdict(int)
        for s, e in meetings:
            diff[s] += 1
            diff[e + 1] -= 1
        pts = sorted(diff.keys())
        active = 0
        covered = 0
        for i in range(len(pts)):
            if i > 0 and active > 0:
                covered += pts[i] - pts[i - 1]
            active += diff[pts[i]]
        return days - covered
