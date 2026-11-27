class Solution {
    public int orderOfLargestPlusSign(int n, int[][] mines) {
        boolean[][] zero = new boolean[n][n];
        for (int[] m : mines) {
            zero[m[0]][m[1]] = true;
        }
        int[][] dp = new int[n][n];
        for (int r = 0; r < n; r++) {
            int cnt = 0;
            for (int c = 0; c < n; c++) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                dp[r][c] = cnt;
            }
            cnt = 0;
            for (int c = n - 1; c >= 0; c--) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                if (cnt < dp[r][c]) {
                    dp[r][c] = cnt;
                }
            }
        }
        int ans = 0;
        for (int c = 0; c < n; c++) {
            int cnt = 0;
            for (int r = 0; r < n; r++) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                if (cnt < dp[r][c]) {
                    dp[r][c] = cnt;
                }
            }
            cnt = 0;
            for (int r = n - 1; r >= 0; r--) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                if (cnt < dp[r][c]) {
                    dp[r][c] = cnt;
                }
                if (dp[r][c] > ans) {
                    ans = dp[r][c];
                }
            }
        }
        return ans;
    }
}
