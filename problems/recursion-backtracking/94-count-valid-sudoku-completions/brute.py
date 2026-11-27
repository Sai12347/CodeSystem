class Solution:
    def countSudokuSolutions(self, board: List[List[int]]) -> int:
        row_s = [set() for _ in range(9)]
        col_s = [set() for _ in range(9)]
        box_s = [set() for _ in range(9)]
        empties = []
        for r in range(9):
            for c in range(9):
                v = board[r][c]
                b = (r // 3) * 3 + (c // 3)
                if v == 0:
                    empties.append((r, c, b))
                else:
                    row_s[r].add(v)
                    col_s[c].add(v)
                    box_s[b].add(v)

        def bt(i: int) -> int:
            if i == len(empties):
                return 1
            r, c, b = empties[i]
            used = row_s[r] | col_s[c] | box_s[b]
            total = 0
            for d in range(1, 10):
                if d not in used:
                    row_s[r].add(d)
                    col_s[c].add(d)
                    box_s[b].add(d)
                    total += bt(i + 1)
                    row_s[r].remove(d)
                    col_s[c].remove(d)
                    box_s[b].remove(d)
            return total

        return bt(0)
