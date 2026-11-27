class Solution {
    public int minCost(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] dist = new int[m][n];
        for (int[] row : dist) Arrays.fill(row, Integer.MAX_VALUE);
        dist[0][0] = 0;
        ArrayDeque<int[]> q = new ArrayDeque<>();
        q.offer(new int[]{0, 0, 0});
        int[][] dirs = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1], d = cur[2];
            if (r == m - 1 && c == n - 1) return d;
            if (d > dist[r][c]) continue;
            int sign = grid[r][c];
            for (int i = 0; i < 4; i++) {
                int nr = r + dirs[i][0], nc = c + dirs[i][1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n) {
                    int cost = (sign == i + 1) ? 0 : 1;
                    if (dist[r][c] + cost < dist[nr][nc]) {
                        dist[nr][nc] = dist[r][c] + cost;
                        if (cost == 0) {
                            q.offerFirst(new int[]{nr, nc, dist[nr][nc]});
                        } else {
                            q.offerLast(new int[]{nr, nc, dist[nr][nc]});
                        }
                    }
                }
            }
        }
        return dist[m - 1][n - 1];
    }
}
