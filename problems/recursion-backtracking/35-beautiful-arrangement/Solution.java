class Solution {
    public int countArrangement(int n) {
        int[][] compat = new int[n + 1][];
        for (int pos = 1; pos <= n; pos++) {
            int cnt = 0;
            for (int v = 1; v <= n; v++) {
                if (pos % v == 0 || v % pos == 0) cnt++;
            }
            compat[pos] = new int[cnt];
            int k = 0;
            for (int v = 1; v <= n; v++) {
                if (pos % v == 0 || v % pos == 0) compat[pos][k++] = v - 1;
            }
        }
        int[] memo = new int[1 << n];
        Arrays.fill(memo, -1);
        return dfs(n, 0, compat, memo);
    }

    private int dfs(int pos, int mask, int[][] compat, int[] memo) {
        if (pos == 0) return 1;
        if (memo[mask] != -1) return memo[mask];
        int total = 0;
        for (int bitIdx : compat[pos]) {
            if (((mask >> bitIdx) & 1) == 0) {
                total += dfs(pos - 1, mask | (1 << bitIdx), compat, memo);
            }
        }
        return memo[mask] = total;
    }
}
