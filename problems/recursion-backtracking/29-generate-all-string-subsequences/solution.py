class Solution:
    def allSubsequences(self, s: str) -> List[str]:
        res: List[str] = []
        path: List[str] = []
        n = len(s)

        def dfs(idx: int) -> None:
            if idx == n:
                if path:
                    res.append("".join(path))
                return
            path.append(s[idx])
            dfs(idx + 1)
            path.pop()
            dfs(idx + 1)

        dfs(0)
        res.sort()
        return res
