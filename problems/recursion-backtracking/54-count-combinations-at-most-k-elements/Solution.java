class Solution {
    public int countCombinationsAtMostK(int[] candidates, int target, int k) {
        int[][] dp = new int[k + 1][target + 1];
        dp[0][0] = 1;
        for (int num : candidates) {
            if (num > target) {
                continue;
            }
            for (int c = 1; c <= k; c++) {
                for (int s = num; s <= target; s++) {
                    dp[c][s] += dp[c - 1][s - num];
                }
            }
        }
        int total = 0;
        for (int c = 0; c <= k; c++) {
            total += dp[c][target];
        }
        return total;
    }
}
