import bisect
from collections import deque
class CircularMedianTracker:
    def __init__(self, windowSize: int) -> None:
        self.k = windowSize
        self.q = deque()
        self.sorted_list = []

    def add(self, val: int) -> None:
        if len(self.q) == self.k:
            old = self.q.popleft()
            idx = bisect.bisect_left(self.sorted_list, old)
            self.sorted_list.pop(idx)
        self.q.append(val)
        bisect.insort(self.sorted_list, val)

    def findMedian(self) -> float:
        n = len(self.sorted_list)
        if n == 0:
            return 0.0
        if n % 2 == 1:
            return float(self.sorted_list[n // 2])
        return (self.sorted_list[n // 2 - 1] + self.sorted_list[n // 2]) / 2.0

    def size(self) -> int:
        return len(self.sorted_list)
