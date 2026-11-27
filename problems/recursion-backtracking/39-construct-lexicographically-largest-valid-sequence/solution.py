class Solution:
    def constructDistancedSequence(self, n: int) -> List[int]:
        length = 2 * n - 1
        res = [0] * length
        used = [False] * (n + 1)

        def dfs(idx: int) -> bool:
            while idx < length and res[idx] != 0:
                idx += 1
            if idx == length:
                return True
            for v in range(n, 0, -1):
                if used[v]:
                    continue
                if v == 1:
                    res[idx] = 1
                    used[1] = True
                    if dfs(idx + 1):
                        return True
                    res[idx] = 0
                    used[1] = False
                elif idx + v < length and res[idx + v] == 0:
                    res[idx] = res[idx + v] = v
                    used[v] = True
                    if dfs(idx + 1):
                        return True
                    res[idx] = res[idx + v] = 0
                    used[v] = False
            return False

        dfs(0)
        return res
