class Solution:
    def senateActionsCount(self, senate: str) -> int:
        from collections import deque
        n = len(senate)
        r_q = deque([i for i, c in enumerate(senate) if c == 'R'])
        d_q = deque([i for i, c in enumerate(senate) if c == 'D'])
        actions = 0
        curr_n = n
        while r_q and d_q:
            r = r_q.popleft()
            d = d_q.popleft()
            actions += 1
            if r < d:
                r_q.append(r + curr_n)
            else:
                d_q.append(d + curr_n)
        return actions
