class Solution:
    def countMazePaths(self, maze: List[List[int]]) -> int:
        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return 0
        ans = 0
        stack = [(0, 0, 1)]
        while stack:
            r, c, mask = stack.pop()
            if r == n - 1 and c == n - 1:
                ans += 1
                continue
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 1:
                    bit = 1 << (nr * n + nc)
                    if not (mask & bit):
                        stack.append((nr, nc, mask | bit))
        return ans
