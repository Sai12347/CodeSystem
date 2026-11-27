class Solution:
    def smallestNumber(self, pattern: str) -> str:
        n = len(pattern)
        used = [False] * 10
        path: List[int] = []

        def dfs(idx: int) -> bool:
            if idx == n + 1:
                return True
            for d in range(1, n + 2):
                if used[d]:
                    continue
                if idx > 0:
                    if pattern[idx - 1] == "I" and path[-1] >= d:
                        continue
                    if pattern[idx - 1] == "D" and path[-1] <= d:
                        continue
                used[d] = True
                path.append(d)
                if dfs(idx + 1):
                    return True
                path.pop()
                used[d] = False
            return False

        dfs(0)
        return "".join(str(d) for d in path)
