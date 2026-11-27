class Solution {
    public int waysToSplit(int[] nums) {
        long MOD = 1_000_000_007L;
        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        long total = pref[n];
        long ans = 0;
        int jMin = 2;
        int jMax = 2;
        for (int i = 1; i <= n - 2; i++) {
            if (jMin < i + 1) {
                jMin = i + 1;
            }
            while (jMin <= n - 1 && pref[jMin] < 2 * pref[i]) {
                jMin++;
            }
            if (jMax < jMin) {
                jMax = jMin;
            }
            while (jMax <= n - 1 && 2 * pref[jMax] <= total + pref[i]) {
                jMax++;
            }
            ans = (ans + jMax - jMin) % MOD;
        }
        return (int) ans;
    }
}
