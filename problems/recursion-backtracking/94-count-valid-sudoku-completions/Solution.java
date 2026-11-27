class Solution {
    public int countSudokuSolutions(int[][] board) {
        int[] rows = new int[9], cols = new int[9], boxes = new int[9];
        int[][] empties = new int[81][3];
        int m = 0;
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                int v = board[r][c];
                int b = (r / 3) * 3 + (c / 3);
                if (v == 0) {
                    empties[m][0] = r;
                    empties[m][1] = c;
                    empties[m][2] = b;
                    m++;
                } else {
                    int bit = 1 << (v - 1);
                    rows[r] |= bit;
                    cols[c] |= bit;
                    boxes[b] |= bit;
                }
            }
        }
        return dfs(0, m, empties, rows, cols, boxes);
    }

    private int dfs(int idx, int m, int[][] empties, int[] rows, int[] cols, int[] boxes) {
        if (idx == m) return 1;
        int bestPos = -1, bestCnt = 10, bestCand = 0;
        for (int i = idx; i < m; i++) {
            int r = empties[i][0], c = empties[i][1], b = empties[i][2];
            int cand = 0x1FF & ~(rows[r] | cols[c] | boxes[b]);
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

        int r = empties[idx][0], c = empties[idx][1], b = empties[idx][2];
        int total = 0, cand = bestCand;
        while (cand != 0) {
            int bit = cand & -cand;
            cand ^= bit;
            rows[r] |= bit;
            cols[c] |= bit;
            boxes[b] |= bit;
            total += dfs(idx + 1, m, empties, rows, cols, boxes);
            rows[r] ^= bit;
            cols[c] ^= bit;
            boxes[b] ^= bit;
        }
        tmp = empties[idx];
        empties[idx] = empties[bestPos];
        empties[bestPos] = tmp;
        return total;
    }
}
