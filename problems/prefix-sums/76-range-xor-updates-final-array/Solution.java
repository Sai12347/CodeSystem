class Solution {
    public int[] rangeXorUpdates(int n, int[][] updates) {
        int[] diff = new int[n + 1];
        for (int[] u : updates) {
            diff[u[0]] ^= u[2];
            diff[u[1] + 1] ^= u[2];
        }
        int[] res = new int[n];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur ^= diff[i];
            res[i] = cur;
        }
        return res;
    }
}
