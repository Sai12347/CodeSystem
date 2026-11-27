class Solution:
    def hasOpenKnightsTour(self, rows: int, cols: int, startRow: int, startCol: int) -> bool:
        total = rows * cols
        if total == 1:
            return True
        if total % 2 == 1 and (startRow + startCol) % 2 == 1:
            return False
        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        adj_mask = [0] * total
        adj_list = [[] for _ in range(total)]
        for r in range(rows):
            for c in range(cols):
                u = r * cols + c
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        v = nr * cols + nc
                        adj_mask[u] |= 1 << v
                        adj_list[u].append(v)
        if any(m == 0 for m in adj_mask):
            return False
        start = startRow * cols + startCol
        if total <= 16:
            # Independent exact Held-Karp bitmask DP (reachable end-vertex bitmask per visited set)
            full = (1 << total) - 1
            dp = [0] * (1 << total)
            dp[1 << start] = 1 << start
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
        # For 17..25 cells, independent DFS with reverse tie-break + connectivity/dead-end verification
        vis = 1 << start
        full = (1 << total) - 1

        def go(u: int, mask: int) -> bool:
            if mask == full:
                return True
            unvis = full ^ mask
            cands = []
            for v in adj_list[u]:
                if unvis & (1 << v):
                    cands.append(((adj_mask[v] & unvis).bit_count(), -v, v))
            cands.sort()
            for _, _, v in cands:
                nm = mask | (1 << v)
                if nm == full:
                    return True
                nunvis = full ^ nm
                # Check if any unvisited neighbor of v becomes isolated with >=2 cells left
                if nunvis.bit_count() >= 2:
                    bad = False
                    for w in adj_list[v]:
                        if (nunvis & (1 << w)) and (adj_mask[w] & nunvis) == 0:
                            bad = True
                            break
                    if bad:
                        continue
                if go(v, nm):
                    return True
            return False

        return go(start, vis)
