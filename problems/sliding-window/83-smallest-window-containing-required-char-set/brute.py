class Solution:
    def smallestWindowCharSet(self, s: str, req: str) -> str:
        req_set = set(req)
        n = len(s)
        best_len = n + 1
        best_start = 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                if s[j] in req_set:
                    seen.add(s[j])
                if len(seen) == len(req_set):
                    if j - i + 1 < best_len:
                        best_len = j - i + 1
                        best_start = i
                    break
        return "" if best_len > n else s[best_start:best_start + best_len]
