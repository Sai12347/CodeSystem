class Solution {
    public int countBoundedParentheses(int n, int maxDepth) {
        int total = 2 * n;
        int[][] memo = new int[total + 1][maxDepth + 1];
        for (int[] row : memo) Arrays.fill(row, -1);
        return dfs(0, 0, total, maxDepth, memo);
    }

    private int dfs(int pos, int depth, int total, int maxDepth, int[][] memo) {
        int rem = total - pos;
        if (depth < 0 || depth > maxDepth || depth > rem) return 0;
        if (pos == total) return depth == 0 ? 1 : 0;
        if (memo[pos][depth] != -1) return memo[pos][depth];
        int ans = dfs(pos + 1, depth + 1, total, maxDepth, memo)
                + dfs(pos + 1, depth - 1, total, maxDepth, memo);
        memo[pos][depth] = ans;
        return ans;
    }
}
