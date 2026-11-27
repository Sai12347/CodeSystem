class Solution:
    def earliestMeetingTick(self, nextIdx: List[int], start1: int, start2: int) -> int:
        n = len(nextIdx)
        p = start1
        q = start2
        for t in range(n):
            if p == q:
                return t
            p = nextIdx[p]
            q = nextIdx[nextIdx[q]]
        return -1
