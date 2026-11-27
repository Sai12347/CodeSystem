class Solution {
    public int maxDistanceToWater(int[][] grid) {
        int n = grid.length;
        Queue<int[]> q = new ArrayDeque<>();
        int waterCount = 0, landCount = 0;
        int[][] dist = new int[n][n];
        for (int[] row : dist) Arrays.fill(row, -1);
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) {
                    waterCount++;
                    dist[r][c] = 0;
                    q.offer(new int[]{r, c});
                } else {
                    landCount++;
                }
            }
        }
        if (waterCount == 0 || landCount == 0) return -1;
        int maxD = 0;
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1];
            for (int[] d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && dist[nr][nc] == -1) {
                    dist[nr][nc] = dist[r][c] + 1;
                    if (grid[nr][nc] == 1) {
                        maxD = Math.max(maxD, dist[nr][nc]);
                    }
                    q.offer(new int[]{nr, nc});
                }
            }
        }
        return maxD;
    }
}
