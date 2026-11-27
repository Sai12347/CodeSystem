class Solution:
    def countWordPaths(self, board: List[List[str]], word: str) -> int:
        m, n = len(board), len(board[0])
        L = len(word)
        stack = []
        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0]:
                    stack.append((r, c, 0, 1 << (r * n + c)))
        ans = 0
        while stack:
            r, c, idx, mask = stack.pop()
            if idx == L - 1:
                ans += 1
                continue
            nxt = word[idx + 1]
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == nxt:
                    bit = 1 << (nr * n + nc)
                    if not (mask & bit):
                        stack.append((nr, nc, idx + 1, mask | bit))
        return ans
