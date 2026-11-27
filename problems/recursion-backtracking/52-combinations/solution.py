class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res: List[List[int]] = []
        path: List[int] = []

        def dfs(start: int) -> None:
            need = k - len(path)
            if need == 0:
                res.append(path.copy())
                return
            limit = n - need + 1
            for num in range(start, limit + 1):
                path.append(num)
                dfs(num + 1)
                path.pop()

        dfs(1)
        return res
