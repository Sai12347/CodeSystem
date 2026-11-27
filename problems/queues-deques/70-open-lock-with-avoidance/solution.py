class Solution:
    def minMovesToTargetLock(self, start: List[int], target: List[int], forbidden: List[List[int]]) -> int:
        from collections import deque
        start_t = tuple(start)
        target_t = tuple(target)
        blocked = {tuple(f) for f in forbidden}
        if start_t in blocked or target_t in blocked:
            return -1
        if start_t == target_t:
            return 0
        q = deque([(start_t, 0)])
        seen = {start_t}
        while q:
            cur, d = q.popleft()
            if cur == target_t:
                return d
            for i in range(3):
                digit = cur[i]
                for delta in (-1, 1):
                    nxt_digit = (digit + delta) % 10
                    nxt = list(cur)
                    nxt[i] = nxt_digit
                    nxt_t = tuple(nxt)
                    if nxt_t not in blocked and nxt_t not in seen:
                        seen.add(nxt_t)
                        q.append((nxt_t, d + 1))
        return -1
