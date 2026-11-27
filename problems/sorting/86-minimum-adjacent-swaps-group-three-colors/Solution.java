class Solution {
    public long minAdjacentSwapsThreeColors(int[] nums) {
        long[] cnt = new long[3];
        long[][] inv = new long[3][3];
        for (int x : nums) {
            for (int prev = 0; prev < 3; prev++) {
                if (prev != x) {
                    inv[prev][x] += cnt[prev];
                }
            }
            cnt[x]++;
        }
        int[][] perms = {
            {0, 1, 2}, {0, 2, 1}, {1, 0, 2},
            {1, 2, 0}, {2, 0, 1}, {2, 1, 0}
        };
        long best = Long.MAX_VALUE;
        for (int[] p : perms) {
            long cost = inv[p[1]][p[0]] + inv[p[2]][p[0]] + inv[p[2]][p[1]];
            if (cost < best) best = cost;
        }
        return best;
    }
}
