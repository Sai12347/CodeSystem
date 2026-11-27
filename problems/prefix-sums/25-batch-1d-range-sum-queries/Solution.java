class Solution {
    public long[] rangeSumQueries(int[] nums, int[][] queries) {
        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        long[] ans = new long[queries.length];
        for (int i = 0; i < queries.length; i++) {
            ans[i] = pref[queries[i][1] + 1] - pref[queries[i][0]];
        }
        return ans;
    }
}
