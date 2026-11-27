class Solution:
    def hasGridHamiltonianPath(self, grid: List[List[int]]) -> bool:
        m, n = len(grid), len(grid[0])
        cells = [(r, c) for r in range(m) for c in range(n) if grid[r][c] == 0]
        id_map = {pos: i for i, pos in enumerate(cells)}
        k = len(cells)
        if k == 1:
            return True
        adj_mask = [0] * k
        for i, (r, c) in enumerate(cells):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (nr, nc) in id_map:
                    adj_mask[i] |= 1 << id_map[(nr, nc)]
        full = (1 << k) - 1
        dp = [0] * (1 << k)
        dp[1] = 1
        for mask in range(1, full):
            ends = dp[mask]
            if not ends:
                continue
            unvis = full ^ mask
            while ends:
                lsb = ends & -ends
                ends ^= lsb
                u = lsb.bit_length() - 1
                nxt = adj_mask[u] & unvis
                while nxt:
                    vb = nxt & -nxt
                    nxt ^= vb
                    dp[mask | vb] |= vb
        return dp[full] != 0
