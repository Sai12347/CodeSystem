class Solution {
    public int countLatinSquares(int[][] grid) {
        int n = grid.length;
        int full = (1 << n) - 1;
        int[] rowM = new int[n], colM = new int[n];
        int[][] empties = new int[n * n][2];
        int m = 0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                int v = grid[r][c];
                if (v == 0) {
                    empties[m][0] = r;
                    empties[m][1] = c;
                    m++;
                } else {
                    int bit = 1 << (v - 1);
                    if ((rowM[r] & bit) != 0 || (colM[c] & bit) != 0) return 0;
                    rowM[r] |= bit;
                    colM[c] |= bit;
                }
            }
        }
        return dfs(0, m, n, full, empties, rowM, colM);
    }

    private int dfs(int idx, int m, int n, int full, int[][] empties, int[] rowM, int[] colM) {
        if (idx == m) return 1;
        int bestPos = -1, bestCnt = n + 1, bestCand = 0;
        for (int i = idx; i < m; i++) {
            int r = empties[i][0], c = empties[i][1];
            int cand = full & ~(rowM[r] | colM[c]);
            int cnt = Integer.bitCount(cand);
            if (cnt == 0) return 0;
            if (cnt < bestCnt) {
                bestCnt = cnt;
                bestPos = i;
                bestCand = cand;
                if (cnt == 1) break;
            }
        }
        int[] tmp = empties[idx];
        empties[idx] = empties[bestPos];
        empties[bestPos] = tmp;

        int r = empties[idx][0], c = empties[idx][1];
        int total = 0, cand = bestCand;
        while (cand != 0) {
            int bit = cand & -cand;
            cand ^= bit;
            rowM[r] |= bit;
            colM[c] |= bit;
            total += dfs(idx + 1, m, n, full, empties, rowM, colM);
            rowM[r] ^= bit;
            colM[c] ^= bit;
        }
        tmp = empties[idx];
        empties[idx] = empties[bestPos];
        empties[bestPos] = tmp;
        return total;
    }
}
