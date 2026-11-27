class Solution:
    def distinctPermutations(self, s: str) -> List[str]:
        chars = sorted(s)
        n = len(chars)
        used = [False] * n
        path: List[str] = []
        res: List[str] = []

        def dfs() -> None:
            if len(path) == n:
                res.append("".join(path))
                return
            for i in range(n):
                if used[i]:
                    continue
                if i > 0 and chars[i] == chars[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(chars[i])
                dfs()
                path.pop()
                used[i] = False

        dfs()
        return res
