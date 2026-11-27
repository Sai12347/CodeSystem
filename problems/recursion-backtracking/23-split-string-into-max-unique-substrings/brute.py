class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        n = len(s)
        best = 1
        for mask in range(1 << (n - 1)):
            seen: set[str] = set()
            prev = 0
            ok = True
            for i in range(n - 1):
                if (mask >> i) & 1:
                    sub = s[prev : i + 1]
                    if sub in seen:
                        ok = False
                        break
                    seen.add(sub)
                    prev = i + 1
            if ok:
                sub = s[prev:n]
                if sub not in seen:
                    seen.add(sub)
                    if len(seen) > best:
                        best = len(seen)
        return best
