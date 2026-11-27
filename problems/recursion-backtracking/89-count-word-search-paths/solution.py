class Solution:
    def countWordPaths(self, board: List[List[str]], word: str) -> int:
        m, n = len(board), len(board[0])
        L = len(word)
        if L > m * n:
            return 0
        bcnt = Counter(ch for row in board for ch in row)
        wcnt = Counter(word)
        for ch, need in wcnt.items():
            if bcnt[ch] < need:
                return 0
        if L == 1:
            return bcnt[word[0]]

        def dfs(r: int, c: int, idx: int) -> int:
            if idx == L - 1:
                return 1
            saved = board[r][c]
            board[r][c] = "#"
            nxt = word[idx + 1]
            total = 0
            if r > 0 and board[r - 1][c] == nxt:
                total += dfs(r - 1, c, idx + 1)
            if r + 1 < m and board[r + 1][c] == nxt:
                total += dfs(r + 1, c, idx + 1)
            if c > 0 and board[r][c - 1] == nxt:
                total += dfs(r, c - 1, idx + 1)
            if c + 1 < n and board[r][c + 1] == nxt:
                total += dfs(r, c + 1, idx + 1)
            board[r][c] = saved
            return total

        ans = 0
        first = word[0]
        for r in range(m):
            for c in range(n):
                if board[r][c] == first:
                    ans += dfs(r, c, 0)
        return ans
