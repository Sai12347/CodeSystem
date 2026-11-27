class Solution:
    def countArrangement(self, n: int) -> int:
        used = [False] * (n + 1)

        def dfs(pos: int) -> int:
            if pos == 0:
                return 1
            total = 0
            for v in range(1, n + 1):
                if not used[v] and (pos % v == 0 or v % pos == 0):
                    used[v] = True
                    total += dfs(pos - 1)
                    used[v] = False
            return total

        return dfs(n)
