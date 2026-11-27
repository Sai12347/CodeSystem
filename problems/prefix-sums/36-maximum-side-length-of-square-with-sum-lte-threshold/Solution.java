class Solution {
    public int maxSideLength(int[][] mat, int threshold) {
        int m = mat.length, n = mat[0].length;
        int[][] pref = new int[m + 1][n + 1];
        int best = 0;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = mat[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
                int cand = best + 1;
                if (i >= cand && j >= cand) {
                    int sq = pref[i][j] - pref[i - cand][j] - pref[i][j - cand] + pref[i - cand][j - cand];
                    if (sq <= threshold) {
                        best = cand;
                    }
                }
            }
        }
        return best;
    }
}
