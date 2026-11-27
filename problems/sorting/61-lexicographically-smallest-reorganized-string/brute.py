class Solution:
    def lexSmallestReorganize(self, s: str) -> str:
        n = len(s)
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        if n <= 8:
            best = []

            def backtrack(prev: int, path: List[str]) -> bool:
                if len(path) == n:
                    best.append("".join(path))
                    return True
                for c in range(26):
                    if cnt[c] > 0 and c != prev:
                        cnt[c] -= 1
                        path.append(chr(97 + c))
                        if backtrack(c, path):
                            return True
                        path.pop()
                        cnt[c] += 1
                return False

            backtrack(-1, [])
            return best[0] if best else ""
        # Direct feasibility-oracle greedy: try 'a'..'z' in order and test exact remaining feasibility
        if max(cnt) > (n + 1) // 2:
            return ""
        res = []
        prev = -1
        for pos in range(n):
            rem_after = n - pos - 1
            for c in range(26):
                if cnt[c] == 0 or c == prev:
                    continue
                cnt[c] -= 1
                ok = cnt[c] <= rem_after // 2
                if ok:
                    limit = (rem_after + 1) // 2
                    for d in range(26):
                        if d != c and cnt[d] > limit:
                            ok = False
                            break
                if ok:
                    res.append(chr(97 + c))
                    prev = c
                    break
                cnt[c] += 1
        return "".join(res)
