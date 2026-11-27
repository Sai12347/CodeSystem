class Solution:
    def validBinaryStrings(self, n: int) -> List[str]:
        res: List[str] = []
        buf = ["0"] * n

        def dfs(idx: int, prev_one: bool) -> None:
            if idx == n:
                res.append("".join(buf))
                return
            buf[idx] = "0"
            dfs(idx + 1, False)
            if not prev_one:
                buf[idx] = "1"
                dfs(idx + 1, True)

        dfs(0, False)
        return res
