class Solution:
    def firstNonRepeating(self, s: str) -> str:
        from collections import deque
        freq = {}
        q = deque()
        res = []
        for c in s:
            freq[c] = freq.get(c, 0) + 1
            q.append(c)
            while q and freq[q[0]] > 1:
                q.popleft()
            res.append(q[0] if q else '#')
        return "".join(res)
