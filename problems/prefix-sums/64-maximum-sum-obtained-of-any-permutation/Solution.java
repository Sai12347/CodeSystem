class Solution {
    public int maxSumRangeQuery(int[] nums, int[][] requests) {
        long MOD = 1_000_000_007L;
        int n = nums.length;
        int[] diff = new int[n + 1];
        for (int[] req : requests) {
            diff[req[0]]++;
            diff[req[1] + 1]--;
        }
        int[] freq = new int[n];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            freq[i] = cur;
        }
        Arrays.sort(freq);
        int[] vals = Arrays.copyOf(nums, n);
        Arrays.sort(vals);
        long ans = 0;
        for (int i = 0; i < n; i++) {
            ans = (ans + (long) freq[i] * vals[i]) % MOD;
        }
        return (int) ans;
    }
}
