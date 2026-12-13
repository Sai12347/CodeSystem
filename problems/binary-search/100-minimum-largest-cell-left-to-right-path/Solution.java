class Solution {
    public int minLargestCellLeftToRight(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int minLeft = grid[0][0], minRight = grid[0][n - 1];
        int hi = grid[0][0];
        for (int r = 0; r < m; r++) {
            if (grid[r][0] < minLeft) minLeft = grid[r][0];
            if (grid[r][n - 1] < minRight) minRight = grid[r][n - 1];
            for (int c = 0; c < n; c++) {
                if (grid[r][c] > hi) hi = grid[r][c];
            }
        }
        int lo = Math.max(minLeft, minRight);
        if (n == 1) {
            return lo;
        }
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};
        int[] qr = new int[m * n];
        int[] qc = new int[m * n];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            boolean[][] vis = new boolean[m][n];
            int head = 0, tail = 0;
            for (int r = 0; r < m; r++) {
                if (grid[r][0] <= mid) {
                    vis[r][0] = true;
                    qr[tail] = r;
                    qc[tail++] = 0;
                }
            }
            boolean ok = false;
            while (head < tail && !ok) {
                int r = qr[head];
                int c = qc[head++];
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d];
                    int nc = c + dc[d];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && !vis[nr][nc] && grid[nr][nc] <= mid) {
                        if (nc == n - 1) {
                            ok = true;
                            break;
                        }
                        vis[nr][nc] = true;
                        qr[tail] = nr;
                        qc[tail++] = nc;
                    }
                }
            }
            if (ok) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
