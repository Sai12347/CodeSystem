class Solution:
    def wordPatternMatch(self, pattern: str, s: str) -> bool:
        m, n = len(pattern), len(s)
        p2s: dict[str, str] = {}
        used: set[str] = set()

        def dfs(pi: int, si: int) -> bool:
            if pi == m and si == n:
                return True
            if pi == m or si == n:
                return False
            ch = pattern[pi]
            if ch in p2s:
                w = p2s[ch]
                if not s.startswith(w, si):
                    return False
                return dfs(pi + 1, si + len(w))

            cnt = 0
            other_min = 0
            for k in range(pi, m):
                c = pattern[k]
                if c == ch:
                    cnt += 1
                elif c in p2s:
                    other_min += len(p2s[c])
                else:
                    other_min += 1

            max_len = (n - si - other_min) // cnt
            if max_len < 1:
                return False

            for length in range(1, max_len + 1):
                sub = s[si : si + length]
                if sub in used:
                    continue
                p2s[ch] = sub
                used.add(sub)
                if dfs(pi + 1, si + length):
                    return True
                del p2s[ch]
                used.remove(sub)
            return False

        return dfs(0, 0)
