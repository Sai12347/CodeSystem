class Solution:
    def allSubsequences(self, s: str) -> List[str]:
        n = len(s)
        out = ["".join(s[i] for i in range(n) if (m >> i) & 1) for m in range(1, 1 << n)]
        out.sort()
        return out
