class Solution {
    public int minZeroArray(int[] nums, int[][] queries) {
        int n = nums.length;
        int q = queries.length;
        long[] diff = new long[n + 1];
        long cur = 0;
        int k = 0;
        for (int i = 0; i < n; i++) {
            while (cur + diff[i] < nums[i]) {
                if (k == q) {
                    return -1;
                }
                int l = queries[k][0], r = queries[k][1], val = queries[k][2];
                k++;
                if (r >= i) {
                    diff[Math.max(l, i)] += val;
                    diff[r + 1] -= val;
                }
            }
            cur += diff[i];
        }
        return k;
    }
}
