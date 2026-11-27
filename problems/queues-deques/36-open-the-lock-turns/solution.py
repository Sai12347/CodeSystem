class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        from collections import deque
        dead = set(deadends)
        if "0000" in dead:
            return -1
        if target == "0000":
            return 0
        q = deque([("0000", 0)])
        seen = {"0000"}
        while q:
            s, d = q.popleft()
            if s == target:
                return d
            for i in range(4):
                digit = int(s[i])
                for delta in (-1, 1):
                    nxt_d = (digit + delta) % 10
                    nxt_s = s[:i] + str(nxt_d) + s[i+1:]
                    if nxt_s not in dead and nxt_s not in seen:
                        seen.add(nxt_s)
                        q.append((nxt_s, d + 1))
        return -1
