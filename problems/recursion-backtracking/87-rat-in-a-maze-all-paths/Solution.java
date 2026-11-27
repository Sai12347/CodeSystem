class Solution {
    public List<String> findMazePaths(int[][] maze) {
        int n = maze.length;
        List<String> res = new ArrayList<>();
        if (maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return res;
        StringBuilder path = new StringBuilder();
        dfs(maze, 0, 0, n, path, res);
        return res;
    }

    private static final char[] DCH = {'D', 'L', 'R', 'U'};
    private static final int[] DR = {1, 0, 0, -1};
    private static final int[] DC = {0, -1, 1, 0};

    private void dfs(int[][] maze, int r, int c, int n, StringBuilder path, List<String> res) {
        if (r == n - 1 && c == n - 1) {
            res.add(path.toString());
            return;
        }
        maze[r][c] = 0;
        for (int d = 0; d < 4; d++) {
            int nr = r + DR[d], nc = c + DC[d];
            if (nr >= 0 && nr < n && nc >= 0 && nc < n && maze[nr][nc] == 1) {
                path.append(DCH[d]);
                dfs(maze, nr, nc, n, path, res);
                path.deleteCharAt(path.length() - 1);
            }
        }
        maze[r][c] = 1;
    }
}
