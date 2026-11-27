class Solution {
    public int[] answerQueries(int[] nums, int[] queries) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        long[] pref = new long[n];
        long s = 0;
        for (int i = 0; i < n; i++) {
            s += arr[i];
            pref[i] = s;
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int lo = 0, hi = n;
            long q = queries[i];
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (pref[mid] <= q) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            ans[i] = lo;
        }
        return ans;
    }
}
