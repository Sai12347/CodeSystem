class Solution:
    def countSudokuSolutions(self, board: List[List[int]]) -> int:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empties: list[tuple[int, int, int]] = []

        for r in range(9):
            for c in range(9):
                v = board[r][c]
                b = (r // 3) * 3 + (c // 3)
                if v == 0:
                    empties.append((r, c, b))
                else:
                    bit = 1 << (v - 1)
                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[b] |= bit

        m = len(empties)
        FULL = 0x1FF

        def dfs(idx: int) -> int:
            if idx == m:
                return 1
            best_pos = -1
            best_cnt = 10
            best_cand = 0
            for i in range(idx, m):
                r, c, b = empties[i]
                cand = FULL & ~(rows[r] | cols[c] | boxes[b])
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
            r, c, b = empties[idx]
            total = 0
            cand = best_cand
            while cand:
                bit = cand & -cand
                cand ^= bit
                rows[r] |= bit
                cols[c] |= bit
                boxes[b] |= bit
                total += dfs(idx + 1)
                rows[r] ^= bit
                cols[c] ^= bit
                boxes[b] ^= bit
            empties[idx], empties[best_pos] = empties[best_pos], empties[idx]
            return total

        return dfs(0)
