class Solution:
    def platesBetweenCandles(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        pref = [0] * (n + 1)
        prev_c = [-1] * n
        last = -1
        for i, ch in enumerate(s):
            pref[i + 1] = pref[i] + (1 if ch == "*" else 0)
            if ch == "|":
                last = i
            prev_c[i] = last
        next_c = [-1] * n
        nxt = -1
        for i in range(n - 1, -1, -1):
            if s[i] == "|":
                nxt = i
            next_c[i] = nxt
        ans = []
        for l, r in queries:
            lc = next_c[l]
            rc = prev_c[r]
            if lc != -1 and rc != -1 and lc < rc:
                ans.append(pref[rc] - pref[lc])
            else:
                ans.append(0)
        return ans
