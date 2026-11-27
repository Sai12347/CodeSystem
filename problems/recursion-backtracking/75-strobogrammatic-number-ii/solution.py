class Solution:
    def findStrobogrammatic(self, n: int) -> List[str]:
        pairs = (("0", "0"), ("1", "1"), ("6", "9"), ("8", "8"), ("9", "6"))
        mids = ("0", "1", "8")
        buf = [""] * n
        res: list[str] = []

        def dfs(lo: int, hi: int) -> None:
            if lo > hi:
                res.append("".join(buf))
                return
            if lo == hi:
                for d in mids:
                    buf[lo] = d
                    res.append("".join(buf))
                return
            for a, b in pairs:
                if lo == 0 and a == "0":
                    continue
                buf[lo] = a
                buf[hi] = b
                dfs(lo + 1, hi - 1)

        dfs(0, n - 1)
        return res
