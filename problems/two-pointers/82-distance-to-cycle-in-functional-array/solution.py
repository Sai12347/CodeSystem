class Solution:
    def tailLength(self, nextIdx: List[int], start: int) -> int:
        slow = nextIdx[start]
        fast = nextIdx[nextIdx[start]]
        while slow != fast:
            slow = nextIdx[slow]
            fast = nextIdx[nextIdx[fast]]
        p1 = start
        p2 = slow
        mu = 0
        while p1 != p2:
            p1 = nextIdx[p1]
            p2 = nextIdx[p2]
            mu += 1
        return mu
