class Solution {
    public long countBoundedInversions(int[] nums, int k) {
        int n = nums.length;
        int[] sorted = Arrays.copyOf(nums, n);
        Arrays.sort(sorted);
        int m = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || sorted[i] != sorted[i - 1]) sorted[m++] = sorted[i];
        }
        int[] bit = new int[m + 1];
        long ans = 0L;
        for (int j = 0; j < n; j++) {
            if (j > k) {
                int oldR = Arrays.binarySearch(sorted, 0, m, nums[j - k - 1]) + 1;
                add(bit, m, oldR, -1);
            }
            int r = Arrays.binarySearch(sorted, 0, m, nums[j]) + 1;
            int win = Math.min(j, k);
            ans += (win - query(bit, r));
            add(bit, m, r, 1);
        }
        return ans;
    }

    private void add(int[] bit, int m, int i, int delta) {
        for (; i <= m; i += i & -i) bit[i] += delta;
    }

    private int query(int[] bit, int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
}
