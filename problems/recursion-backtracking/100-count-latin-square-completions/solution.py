class Solution:
    def countLatinSquares(self, grid: List[List[int]]) -> int:
        n = len(grid)
        full = (1 << n) - 1
        row_m = [0] * n
        col_m = [0] * n
        empties: list[tuple[int, int]] = []

        for r in range(n):
            for c in range(n):
                v = grid[r][c]
                if v == 0:
                    empties.append((r, c))
                else:
                    bit = 1 << (v - 1)
                    if (row_m[r] & bit) or (col_m[c] & bit):
                        return 0
                    row_m[r] |= bit
                    col_m[c] |= bit

        m = len(empties)

        def dfs(idx: int) -> int:
            if idx == m:
                return 1
            best_pos = -1
            best_cnt = n + 1
            best_cand = 0
            for i in range(idx, m):
                r, c = empties[i]
                cand = full & ~(row_m[r] | col_m[c])
                cnt = cand.bit_count()
                if cnt == 0:
                    return 0
                if cnt < best_cnt:
                    best_cnt = cnt
                    best_pos = i
                    best_cand = cand
                    if cnt == 1:
                        break
            empties[idx], empties[best_pos] = empties[best_pos], empties[idx]
            r, c = empties[idx]
            total = 0
            cand = best_cand
            while cand:
                bit = cand & -cand
                cand ^= bit
                row_m[r] |= bit
                col_m[c] |= bit
                total += dfs(idx + 1)
                row_m[r] ^= bit
                col_m[c] ^= bit
            empties[idx], empties[best_pos] = empties[best_pos], empties[idx]
            return total

        return dfs(0)
