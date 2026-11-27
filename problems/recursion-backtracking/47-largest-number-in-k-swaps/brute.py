class Solution:
    def largestNumberInKSwaps(self, s: str, k: int) -> str:
        n = len(s)
        frontier = {s}
        seen = {s}
        best = s
        for _ in range(k):
            nxt_frontier = set()
            for cur in frontier:
                a = list(cur)
                for i in range(n):
                    for j in range(i + 1, n):
                        if a[i] != a[j]:
                            a[i], a[j] = a[j], a[i]
                            cand = "".join(a)
                            if cand not in seen:
                                seen.add(cand)
                                nxt_frontier.add(cand)
                                if cand > best:
                                    best = cand
                            a[i], a[j] = a[j], a[i]
            if not nxt_frontier:
                break
            frontier = nxt_frontier
        return best
