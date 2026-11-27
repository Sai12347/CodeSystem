class Solution:
    def countNRooks(self, board: List[List[int]]) -> int:
        n = len(board)
        avail = [0] * n
        for r in range(n):
            m = 0
            for c in range(n):
                if board[r][c] == 0:
                    m |= 1 << c
            avail[r] = m
        order = sorted(range(n), key=lambda r: avail[r].bit_count())

        def bt(idx: int, used: int) -> int:
            if idx == n:
                return 1
            choices = avail[order[idx]] & ~used
            total = 0
            while choices:
                bit = choices & -choices
                choices ^= bit
                total += bt(idx + 1, used | bit)
            return total

        return bt(0, 0)
