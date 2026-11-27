class Solution:
    def countNRooks(self, board: List[List[int]]) -> int:
        n = len(board)
        avail = [0] * n
        for r in range(n):
            mask = 0
            for c in range(n):
                if board[r][c] == 0:
                    mask |= 1 << c
            if mask == 0:
                return 0
            avail[r] = mask

        dp = [0] * (1 << n)
        dp[0] = 1
        for mask in range(1 << n):
            ways = dp[mask]
            if ways == 0:
                continue
            r = mask.bit_count()
            if r == n:
                continue
            choices = avail[r] & ~mask
            while choices:
                bit = choices & -choices
                choices ^= bit
                dp[mask | bit] += ways
        return dp[(1 << n) - 1]
