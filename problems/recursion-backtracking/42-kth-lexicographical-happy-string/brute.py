class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        res: List[str] = []
        buf: List[str] = []

        def dfs() -> None:
            if len(buf) == n:
                res.append("".join(buf))
                return
            for ch in ("a", "b", "c"):
                if not buf or buf[-1] != ch:
                    buf.append(ch)
                    dfs()
                    buf.pop()

        dfs()
        return res[k - 1] if k <= len(res) else "" 
