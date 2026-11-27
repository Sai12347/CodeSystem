class Solution:
    def findMaxValueOfEquation(self, points: List[List[int]], k: int) -> int:
        dq: deque[tuple[int, int]] = deque()
        best = -10**18
        for x, y in points:
            while dq and x - dq[0][1] > k:
                dq.popleft()
            if dq:
                val = y + x + dq[0][0]
                if val > best:
                    best = val
            key = y - x
            while dq and dq[-1][0] <= key:
                dq.pop()
            dq.append((key, x))
        return best
