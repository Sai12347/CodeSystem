class Solution {
    public int maxCompatibilitySum(int[][] students, int[][] mentors) {
        int m = students.length, n = students[0].length;
        int[][] compat = new int[m][m];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < m; j++) {
                int s = 0;
                for (int k = 0; k < n; k++) {
                    if (students[i][k] == mentors[j][k]) s++;
                }
                compat[i][j] = s;
            }
        }
        int[] memo = new int[1 << m];
        Arrays.fill(memo, -1);
        return dfs(0, 0, m, compat, memo);
    }

    private int dfs(int idx, int mask, int m, int[][] compat, int[] memo) {
        if (idx == m) return 0;
        if (memo[mask] != -1) return memo[mask];
        int best = 0;
        for (int j = 0; j < m; j++) {
            if (((mask >> j) & 1) == 0) {
                int val = compat[idx][j] + dfs(idx + 1, mask | (1 << j), m, compat, memo);
                if (val > best) best = val;
            }
        }
        return memo[mask] = best;
    }
}
