class Solution {
    public int countKnightPaths(int rows, int cols, int startRow, int startCol, int k) {
        boolean[][] visited = new boolean[rows][cols];
        visited[startRow][startCol] = true;
        return dfs(startRow, startCol, k, rows, cols, visited);
    }

    private static final int[] DR = {-2, -2, -1, -1, 1, 1, 2, 2};
    private static final int[] DC = {-1, 1, -2, 2, -2, 2, -1, 1};

    private int dfs(int r, int c, int rem, int rows, int cols, boolean[][] visited) {
        if (rem == 0) return 1;
        int total = 0;
        for (int d = 0; d < 8; d++) {
            int nr = r + DR[d], nc = c + DC[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && !visited[nr][nc]) {
                visited[nr][nc] = true;
                total += dfs(nr, nc, rem - 1, rows, cols, visited);
                visited[nr][nc] = false;
            }
        }
        return total;
    }
}
