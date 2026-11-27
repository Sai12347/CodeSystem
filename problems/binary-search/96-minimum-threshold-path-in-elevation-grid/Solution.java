class Solution {
    public int minThresholdPath(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int lo = Math.max(grid[0][0], grid[m - 1][n - 1]);
        int hi = lo;
        for (int[] row : grid) {
            for (int v : row) {
                if (v > hi) hi = v;
            }
        }
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};
        int[] qr = new int[m * n];
        int[] qc = new int[m * n];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            boolean reached = (m == 1 && n == 1);
            if (!reached) {
                boolean[][] vis = new boolean[m][n];
                vis[0][0] = true;
                int head = 0, tail = 0;
                qr[tail] = 0;
                qc[tail++] = 0;
                while (head < tail && !reached) {
                    int r = qr[head];
                    int c = qc[head++];
                    for (int d = 0; d < 4; d++) {
                        int nr = r + dr[d];
                        int nc = c + dc[d];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && !vis[nr][nc] && grid[nr][nc] <= mid) {
                            if (nr == m - 1 && nc == n - 1) {
                                reached = true;
                                break;
                            }
                            vis[nr][nc] = true;
                            qr[tail] = nr;
                            qc[tail++] = nc;
                        }
                    }
                }
            }
            if (reached) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
