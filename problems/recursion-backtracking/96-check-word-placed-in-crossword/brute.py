class Solution:
    def placeWordInCrossword(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        L = len(word)
        dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))
        for r in range(m):
            for c in range(n):
                if board[r][c] == "#":
                    continue
                for dr, dc in dirs:
                    pr, pc = r - dr, c - dc
                    if 0 <= pr < m and 0 <= pc < n and board[pr][pc] != "#":
                        continue
                    er, ec = r + L * dr, c + L * dc
                    if 0 <= er < m and 0 <= ec < n and board[er][ec] != "#":
                        continue
                    ok = True
                    for i in range(L):
                        nr, nc = r + i * dr, c + i * dc
                        if not (0 <= nr < m and 0 <= nc < n):
                            ok = False
                            break
                        ch = board[nr][nc]
                        if ch == "#" or (ch != " " and ch != word[i]):
                            ok = False
                            break
                    if ok:
                        return True
        return False
