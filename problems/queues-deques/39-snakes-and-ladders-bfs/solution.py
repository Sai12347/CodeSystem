class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        from collections import deque
        n = len(board)
        def get_rc(square):
            r = (square - 1) // n
            c = (square - 1) % n
            if r % 2 == 1:
                c = n - 1 - c
            return n - 1 - r, c

        q = deque([(1, 0)])
        seen = {1}
        while q:
            curr, moves = q.popleft()
            if curr == n * n:
                return moves
            for roll in range(1, 7):
                nxt = curr + roll
                if nxt > n * n:
                    break
                r, c = get_rc(nxt)
                dest = board[r][c] if board[r][c] != -1 else nxt
                if dest not in seen:
                    seen.add(dest)
                    q.append((dest, moves + 1))
        return -1
