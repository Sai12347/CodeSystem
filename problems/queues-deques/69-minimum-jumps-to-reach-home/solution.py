class Solution:
    def minimumJumps(self, forbidden: List[int], a: int, b: int, x: int) -> int:
        from collections import deque
        blocked = set(forbidden)
        limit = max(max(forbidden) + a + b, x + b) + 500
        q = deque([(0, 0, False)])  # pos, steps, jumped_back
        seen = set([(0, False)])
        while q:
            pos, steps, back = q.popleft()
            if pos == x:
                return steps
            # Jump forward
            fwd = pos + a
            if fwd <= limit and fwd not in blocked and (fwd, False) not in seen:
                seen.add((fwd, False))
                q.append((fwd, steps + 1, False))
            # Jump backward
            if not back:
                bwd = pos - b
                if bwd >= 0 and bwd not in blocked and (bwd, True) not in seen:
                    seen.add((bwd, True))
                    q.append((bwd, steps + 1, True))
        return -1
