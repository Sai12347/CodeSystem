class Solution:
    def cycleLength(self, nextIdx: List[int], start: int) -> int:
        slow = nextIdx[start]
        fast = nextIdx[nextIdx[start]]
        while slow != fast:
            slow = nextIdx[slow]
            fast = nextIdx[nextIdx[fast]]
        length = 1
        curr = nextIdx[slow]
        while curr != slow:
            curr = nextIdx[curr]
            length += 1
        return length
