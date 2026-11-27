class Solution:
    def findMazePaths(self, maze: List[List[int]]) -> List[str]:
        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return []
        ans = []
        q = deque([(0, 0, 1, "")])
        while q:
            r, c, mask, p = q.popleft()
            if r == n - 1 and c == n - 1:
                ans.append(p)
                continue
            for ch, dr, dc in (("U", -1, 0), ("R", 0, 1), ("D", 1, 0), ("L", 0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 1:
                    bit = 1 << (nr * n + nc)
                    if not (mask & bit):
                        q.append((nr, nc, mask | bit, p + ch))
        ans.sort()
        return ans
