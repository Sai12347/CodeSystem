class Solution {
    public int latestDayToCross(int row, int col, int[][] cells) {
        int total = cells.length;
        int lo = 0, hi = total;
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};
        int[] qr = new int[row * col];
        int[] qc = new int[row * col];
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            boolean[][] blocked = new boolean[row][col];
            for (int i = 0; i < mid; i++) {
                blocked[cells[i][0] - 1][cells[i][1] - 1] = true;
            }
            int head = 0, tail = 0;
            for (int c = 0; c < col; c++) {
                if (!blocked[0][c]) {
                    blocked[0][c] = true;
                    qr[tail] = 0;
                    qc[tail++] = c;
                }
            }
            boolean ok = false;
            while (head < tail && !ok) {
                int r = qr[head];
                int c = qc[head++];
                if (r == row - 1) {
                    ok = true;
                    break;
                }
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d];
                    int nc = c + dc[d];
                    if (nr >= 0 && nr < row && nc >= 0 && nc < col && !blocked[nr][nc]) {
                        if (nr == row - 1) {
                            ok = true;
                            break;
                        }
                        blocked[nr][nc] = true;
                        qr[tail] = nr;
                        qc[tail++] = nc;
                    }
                }
            }
            if (ok) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
