class Solution {
    public boolean[] isArraySpecial(int[] nums, int[][] queries) {
        int n = nums.length;
        int[] pref = new int[n];
        for (int i = 0; i < n - 1; i++) {
            pref[i + 1] = pref[i] + (((nums[i] & 1) == (nums[i + 1] & 1)) ? 1 : 0);
        }
        boolean[] ans = new boolean[queries.length];
        for (int i = 0; i < queries.length; i++) {
            ans[i] = pref[queries[i][1]] == pref[queries[i][0]];
        }
        return ans;
    }
}
