class Solution:
    def getFactors(self, n: int) -> List[List[int]]:
        res = []

        def dfs(start: int, rem: int, path: List[int]) -> None:
            if rem == 1:
                if len(path) >= 2:
                    res.append(path.copy())
                return
            for d in range(start, rem + 1):
                if rem % d == 0 and d < n:
                    path.append(d)
                    dfs(d, rem // d, path)
                    path.pop()

        dfs(2, n, [])
        return res
