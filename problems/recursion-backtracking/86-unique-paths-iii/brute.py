class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cells = []
        idx_map = {}
        start_i = end_i = -1
        for r in range(m):
            for c in range(n):
                if grid[r][c] != -1:
                    idx_map[(r, c)] = len(cells)
                    if grid[r][c] == 1:
                        start_i = len(cells)
                    elif grid[r][c] == 2:
                        end_i = len(cells)
                    cells.append((r, c))
        k = len(cells)
        adj = [[] for _ in range(k)]
        for i, (r, c) in enumerate(cells):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (nr, nc) in idx_map:
                    adj[i].append(idx_map[(nr, nc)])
        full = (1 << k) - 1
        dp = [defaultdict(int) for _ in range(k)]
        dp[start_i][1 << start_i] = 1
        # Process masks in increasing popcount order
        by_pc: dict[int, list[tuple[int, int]]] = defaultdict(list)
        layers: list[dict[tuple[int, int], int]] = [defaultdict(int) for _ in range(k)]
        layers[0][(start_i, 1 << start_i)] = 1
        for step in range(k - 1):
            cur_layer = layers[step]
            nxt_layer = layers[step + 1]
            for (u, mask), ways in cur_layer.items():
                if u == end_i:
                    continue
                for v in adj[u]:
                    if not (mask & (1 << v)):
                        nxt_layer[(v, mask | (1 << v))] += ways
        return layers[k - 1].get((end_i, full), 0)
