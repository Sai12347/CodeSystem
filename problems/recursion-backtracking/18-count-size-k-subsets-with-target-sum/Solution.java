class Solution {
    public int countSizeKSubsets(int[] nums, int k, int target) {
        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) pref[i + 1] = pref[i] + arr[i];
        return dfs(arr, pref, 0, k, target);
    }

    private int dfs(int[] arr, int[] pref, int idx, int need, int rem) {
        if (need == 0) return rem == 0 ? 1 : 0;
        int n = arr.length;
        if (n - idx < need) return 0;
        int lo = pref[idx + need] - pref[idx];
        int hi = pref[n] - pref[n - need];
        if (rem < lo || rem > hi) return 0;
        return dfs(arr, pref, idx + 1, need - 1, rem - arr[idx])
             + dfs(arr, pref, idx + 1, need, rem);
    }
}
