class Solution {
    public int countPalindromePartitions(String s) {
        int n = s.length();
        boolean[][] pal = new boolean[n][n];
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) {
                if (s.charAt(i) == s.charAt(j) && (j - i <= 2 || pal[i + 1][j - 1])) {
                    pal[i][j] = true;
                }
            }
        }
        int[] memo = new int[n + 1];
        Arrays.fill(memo, -1);
        return dfs(0, n, pal, memo);
    }

    private int dfs(int start, int n, boolean[][] pal, int[] memo) {
        if (start == n) return 1;
        if (memo[start] != -1) return memo[start];
        int total = 0;
        for (int end = start; end < n; end++) {
            if (pal[start][end]) total += dfs(end + 1, n, pal, memo);
        }
        return memo[start] = total;
    }
}
