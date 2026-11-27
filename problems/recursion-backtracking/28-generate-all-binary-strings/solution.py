class Solution:
    def generateBinaryStrings(self, n: int) -> List[str]:
        res: List[str] = []
        buf = ["0"] * n

        def dfs(idx: int) -> None:
            if idx == n:
                res.append("".join(buf))
                return
            buf[idx] = "0"
            dfs(idx + 1)
            buf[idx] = "1"
            dfs(idx + 1)

        dfs(0)
        return res
