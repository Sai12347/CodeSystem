class Solution {
    public int maxSumMinProduct(int[] nums) {
        final long MOD = 1_000_000_007L;
        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        int[] st = new int[n + 1];
        int top = 0;
        long best = 0L;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? nums[i] : 0;
            while (top > 0 && nums[st[top - 1]] >= cur) {
                int mid = st[--top];
                int l = top == 0 ? 0 : st[top - 1] + 1;
                long prod = (long) nums[mid] * (pref[i] - pref[l]);
                if (prod > best) best = prod;
            }
            st[top++] = i;
        }
        return (int) (best % MOD);
    }
}
