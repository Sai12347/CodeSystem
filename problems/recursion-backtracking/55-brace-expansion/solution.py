class Solution:
    def expand(self, s: str) -> List[str]:
        groups: List[List[str]] = []
        i = 0
        n = len(s)
        while i < n:
            if s[i] == "{":
                j = s.index("}", i)
                opts = sorted(s[i + 1 : j].split(","))
                groups.append(opts)
                i = j + 1
            else:
                groups.append([s[i]])
                i += 1
        res: List[str] = []
        path: List[str] = []

        def dfs(idx: int) -> None:
            if idx == len(groups):
                res.append("".join(path))
                return
            for ch in groups[idx]:
                path.append(ch)
                dfs(idx + 1)
                path.pop()

        dfs(0)
        return res
