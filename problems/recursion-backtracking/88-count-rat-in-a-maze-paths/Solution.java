class Solution {
    public int countMazePaths(int[][] maze) {
        int n = maze.length;
        if (maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return 0;
        return dfs(maze, 0, 0, n);
    }

    private int dfs(int[][] maze, int r, int c, int n) {
        if (r == n - 1 && c == n - 1) return 1;
        maze[r][c] = 0;
        int total = 0;
        if (r + 1 < n && maze[r + 1][c] == 1) total += dfs(maze, r + 1, c, n);
        if (r > 0 && maze[r - 1][c] == 1) total += dfs(maze, r - 1, c, n);
        if (c + 1 < n && maze[r][c + 1] == 1) total += dfs(maze, r, c + 1, n);
        if (c > 0 && maze[r][c - 1] == 1) total += dfs(maze, r, c - 1, n);
        maze[r][c] = 1;
        return total;
    }
}
