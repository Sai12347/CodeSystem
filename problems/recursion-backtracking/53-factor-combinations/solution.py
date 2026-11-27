class Solution:
    def getFactors(self, n: int) -> List[List[int]]:
        res: List[List[int]] = []
        path: List[int] = []

        def dfs(start: int, rem: int) -> None:
            f = start
            while f * f <= rem:
                if rem % f == 0:
                    path.append(f)
                    res.append(path + [rem // f])
                    dfs(f, rem // f)
                    path.pop()
                f += 1

        dfs(2, n)
        return res
