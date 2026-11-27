class Solution {
    public int countEvenSumSubmatrices(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            int[] colPar = new int[n];
            for (int r2 = r1; r2 < m; r2++) {
                int evenCnt = 1, oddCnt = 0, pref = 0;
                for (int c = 0; c < n; c++) {
                    colPar[c] ^= (grid[r2][c] & 1);
                    pref ^= colPar[c];
                    if (pref == 0) {
                        total += evenCnt++;
                    } else {
                        total += oddCnt++;
                    }
                }
            }
        }
        return total;
    }
}
