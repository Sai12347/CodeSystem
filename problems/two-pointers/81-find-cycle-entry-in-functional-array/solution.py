class Solution:
    def findCycleEntry(self, nextIdx: List[int], start: int) -> int:
        slow = nextIdx[start]
        fast = nextIdx[nextIdx[start]]
        while slow != fast:
            slow = nextIdx[slow]
            fast = nextIdx[nextIdx[fast]]
        p1 = start
        p2 = slow
        while p1 != p2:
            p1 = nextIdx[p1]
            p2 = nextIdx[p2]
        return p1
