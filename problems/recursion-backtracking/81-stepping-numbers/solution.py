class Solution:
    def countSteppingNumbers(self, low: int, high: int) -> List[int]:
        res: list[int] = []
        if low == 0:
            res.append(0)
        q = deque(range(1, 10))
        while q:
            cur = q.popleft()
            if cur > high:
                continue
            if cur >= low:
                res.append(cur)
            last = cur % 10
            if last > 0:
                nxt = cur * 10 + (last - 1)
                if nxt <= high:
                    q.append(nxt)
            if last < 9:
                nxt = cur * 10 + (last + 1)
                if nxt <= high:
                    q.append(nxt)
        return res
