class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        n = len(s)
        seen: set[str] = set()
        best = 0

        def dfs(start: int) -> None:
            nonlocal best
            if start == n:
                if len(seen) > best:
                    best = len(seen)
                return
            if len(seen) + (n - start) <= best:
                return
            for end in range(start + 1, n + 1):
                sub = s[start:end]
                if sub not in seen:
                    seen.add(sub)
                    dfs(end)
                    seen.remove(sub)

        dfs(0)
        return best
