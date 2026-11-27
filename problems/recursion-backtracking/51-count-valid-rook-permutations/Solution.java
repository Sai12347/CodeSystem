class Solution {
    public int countAllowedPermutations(int[][] allowed) {
        int n = allowed.length;
        int[] rowMasks = new int[n];
        for (int i = 0; i < n; i++) {
            int m = 0;
            for (int j = 0; j < n; j++) {
                if (allowed[i][j] == 1) {
                    m |= (1 << j);
                }
            }
            rowMasks[i] = m;
        }
        int size = 1 << n;
        int[] dp = new int[size];
        dp[0] = 1;
        for (int mask = 0; mask < size - 1; mask++) {
            int ways = dp[mask];
            if (ways == 0) {
                continue;
            }
            int row = Integer.bitCount(mask);
            int avail = rowMasks[row] & ~mask;
            while (avail != 0) {
                int lsb = avail & -avail;
                dp[mask | lsb] += ways;
                avail ^= lsb;
            }
        }
        return dp[size - 1];
    }
}
