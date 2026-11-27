class Solution {
    public int countNRooks(int[][] board) {
        int n = board.length;
        int[] avail = new int[n];
        for (int r = 0; r < n; r++) {
            int mask = 0;
            for (int c = 0; c < n; c++) {
                if (board[r][c] == 0) mask |= (1 << c);
            }
            if (mask == 0) return 0;
            avail[r] = mask;
        }
        int size = 1 << n;
        int[] dp = new int[size];
        dp[0] = 1;
        for (int mask = 0; mask < size - 1; mask++) {
            int ways = dp[mask];
            if (ways == 0) continue;
            int r = Integer.bitCount(mask);
            int choices = avail[r] & ~mask;
            while (choices != 0) {
                int bit = choices & -choices;
                choices ^= bit;
                dp[mask | bit] += ways;
            }
        }
        return dp[size - 1];
    }
}
