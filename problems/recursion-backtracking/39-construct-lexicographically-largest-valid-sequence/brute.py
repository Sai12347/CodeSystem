class Solution:
    def constructDistancedSequence(self, n: int) -> List[int]:
        length = 2 * n - 1
        if n <= 6:
            best: List[int] = []
            cur = [0] * length

            def all_dfs(idx: int, mask: int) -> None:
                nonlocal best
                while idx < length and cur[idx] != 0:
                    idx += 1
                if idx == length:
                    if cur > best:
                        best = cur.copy()
                    return
                for v in range(1, n + 1):
                    if (mask >> v) & 1:
                        continue
                    if v == 1:
                        cur[idx] = 1
                        all_dfs(idx + 1, mask | 2)
                        cur[idx] = 0
                    elif idx + v < length and cur[idx + v] == 0:
                        cur[idx] = cur[idx + v] = v
                        all_dfs(idx + 1, mask | (1 << v))
                        cur[idx] = cur[idx + v] = 0

            all_dfs(0, 0)
            return best

        ans = [0] * length

        def fast_dfs(idx: int, mask: int) -> bool:
            while idx < length and ans[idx] != 0:
                idx += 1
            if idx == length:
                return True
            for v in range(n, 0, -1):
                if (mask >> v) & 1:
                    continue
                if v == 1:
                    ans[idx] = 1
                    if fast_dfs(idx + 1, mask | 2):
                        return True
                    ans[idx] = 0
                elif idx + v < length and ans[idx + v] == 0:
                    ans[idx] = ans[idx + v] = v
                    if fast_dfs(idx + 1, mask | (1 << v)):
                        return True
                    ans[idx] = ans[idx + v] = 0
            return False

        assert fast_dfs(0, 0)
        assert ans.count(1) == 1
        for v in range(2, n + 1):
            p = [i for i, x in enumerate(ans) if x == v]
            assert len(p) == 2 and p[1] - p[0] == v
        return ans
