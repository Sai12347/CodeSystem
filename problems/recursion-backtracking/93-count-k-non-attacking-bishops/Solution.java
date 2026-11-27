class Solution {
    public int countBishops(int n, int k) {
        if (k == 0) return 1;
        if (k > 2 * n - 1) return 0;
        List<Integer> evenLens = new ArrayList<>();
        List<Integer> oddLens = new ArrayList<>();
        for (int d = 0; d < 2 * n - 1; d++) {
            int len = d < n ? d + 1 : 2 * n - 1 - d;
            if ((d & 1) == 0) evenLens.add(len);
            else oddLens.add(len);
        }
        Collections.sort(evenLens);
        Collections.sort(oddLens);
        int[] dpE = solveColor(evenLens, k);
        int[] dpO = solveColor(oddLens, k);
        int ans = 0;
        for (int j = 0; j <= k; j++) {
            ans += dpE[j] * dpO[k - j];
        }
        return ans;
    }

    private int[] solveColor(List<Integer> lens, int k) {
        int[] dp = new int[k + 1];
        dp[0] = 1;
        for (int L : lens) {
            for (int j = Math.min(k, L); j >= 1; j--) {
                dp[j] += dp[j - 1] * (L - j + 1);
            }
        }
        return dp;
    }
}
