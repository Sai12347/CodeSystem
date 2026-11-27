class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        intervals = sorted(meetings)
        covered = 0
        cur_s, cur_e = intervals[0]
        for s, e in intervals[1:]:
            if s <= cur_e:
                if e > cur_e:
                    cur_e = e
            else:
                covered += cur_e - cur_s + 1
                cur_s, cur_e = s, e
        covered += cur_e - cur_s + 1
        return days - covered
