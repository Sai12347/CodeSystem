class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        res: List[str] = []
        buf = list(s)
        n = len(buf)

        def dfs(idx: int) -> None:
            if idx == n:
                res.append("".join(buf))
                return
            ch = buf[idx]
            if ch.isalpha():
                buf[idx] = ch.lower()
                dfs(idx + 1)
                buf[idx] = ch.upper()
                dfs(idx + 1)
            else:
                dfs(idx + 1)

        dfs(0)
        return res
