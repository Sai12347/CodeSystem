class Solution:
    def wordPatternMatch(self, pattern: str, s: str) -> bool:
        m, n = len(pattern), len(s)
        p2s: dict[str, str] = {}
        s2p: dict[str, str] = {}

        def go(pi: int, si: int) -> bool:
            if pi == m and si == n:
                return True
            if pi == m or si == n or (n - si) < (m - pi):
                return False
            c = pattern[pi]
            if c in p2s:
                w = p2s[c]
                return s[si : si + len(w)] == w and go(pi + 1, si + len(w))
            for end in range(si + 1, n - (m - pi - 1) + 1):
                sub = s[si:end]
                if sub not in s2p:
                    p2s[c] = sub
                    s2p[sub] = c
                    if go(pi + 1, end):
                        return True
                    del p2s[c]
                    del s2p[sub]
            return False

        return go(0, 0)
