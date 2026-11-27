class Solution:
    def placeWordInCrossword(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        L = len(word)

        def match_row(r: int, start: int) -> bool:
            fwd = True
            bwd = True
            for i in range(L):
                ch = board[r][start + i]
                if ch != " ":
                    if ch != word[i]:
                        fwd = False
                    if ch != word[L - 1 - i]:
                        bwd = False
                    if not fwd and not bwd:
                        return False
            return True

        def match_col(c: int, start: int) -> bool:
            fwd = True
            bwd = True
            for i in range(L):
                ch = board[start + i][c]
                if ch != " ":
                    if ch != word[i]:
                        fwd = False
                    if ch != word[L - 1 - i]:
                        bwd = False
                    if not fwd and not bwd:
                        return False
            return True

        for r in range(m):
            c = 0
            while c < n:
                if board[r][c] == "#":
                    c += 1
                    continue
                start = c
                while c < n and board[r][c] != "#":
                    c += 1
                if c - start == L and match_row(r, start):
                    return True

        for c in range(n):
            r = 0
            while r < m:
                if board[r][c] == "#":
                    r += 1
                    continue
                start = r
                while r < m and board[r][c] != "#":
                    r += 1
                if r - start == L and match_col(c, start):
                    return True

        return False
