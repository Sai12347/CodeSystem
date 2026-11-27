class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        rem_l = 0
        rem_r = 0
        for ch in s:
            if ch == "(":
                rem_l += 1
            elif ch == ")":
                if rem_l > 0:
                    rem_l -= 1
                else:
                    rem_r += 1

        n = len(s)
        suf_r = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf_r[i] = suf_r[i + 1] + (1 if s[i] == ")" else 0)

        res: set[str] = set()
        path: list[str] = []

        def dfs(idx: int, rl: int, rr: int, opened: int) -> None:
            if opened < 0 or opened > suf_r[idx] or n - idx < rl + rr:
                return
            if idx == n:
                if rl == 0 and rr == 0 and opened == 0:
                    res.add("".join(path))
                return
            ch = s[idx]
            if ch == "(":
                if rl > 0:
                    dfs(idx + 1, rl - 1, rr, opened)
                path.append(ch)
                dfs(idx + 1, rl, rr, opened + 1)
                path.pop()
            elif ch == ")":
                if rr > 0:
                    dfs(idx + 1, rl, rr - 1, opened)
                if opened > 0:
                    path.append(ch)
                    dfs(idx + 1, rl, rr, opened - 1)
                    path.pop()
            else:
                path.append(ch)
                dfs(idx + 1, rl, rr, opened)
                path.pop()

        dfs(0, rem_l, rem_r, 0)
        return sorted(res)
