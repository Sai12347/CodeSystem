class Solution:
    def assignBikes(self, workers: List[List[int]], bikes: List[List[int]]) -> int:
        n = len(workers)
        m = len(bikes)
        dist = [
            [abs(workers[i][0] - bikes[j][0]) + abs(workers[i][1] - bikes[j][1]) for j in range(m)]
            for i in range(n)
        ]
        # Branch-and-bound backtracking with optimistic suffix lower bound
        suffix_lb = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix_lb[i] = suffix_lb[i + 1] + min(dist[i])
        order = [sorted(range(m), key=lambda b, i=i: dist[i][b]) for i in range(n)]
        used = [False] * m
        best = [10**9]

        def dfs(w: int, cur: int) -> None:
            if cur + suffix_lb[w] >= best[0]:
                return
            if w == n:
                best[0] = cur
                return
            for b in order[w]:
                if not used[b]:
                    used[b] = True
                    dfs(w + 1, cur + dist[w][b])
                    used[b] = False

        dfs(0, 0)
        return best[0]
