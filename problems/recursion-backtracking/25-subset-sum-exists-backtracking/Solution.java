class Solution {
    public boolean subsetSumExists(int[] nums, int target) {
        if (target == 0) return true;
        int[] filtered = new int[nums.length];
        int n = 0;
        for (int x : nums) {
            if (x <= target) filtered[n++] = x;
        }
        Arrays.sort(filtered, 0, n);
        for (int i = 0, j = n - 1; i < j; i++, j--) {
            int t = filtered[i];
            filtered[i] = filtered[j];
            filtered[j] = t;
        }
        int[] suf = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + filtered[i];
        if (suf[0] < target) return false;
        Set<Long> dead = new HashSet<>();
        return dfs(filtered, suf, n, 0, target, dead);
    }

    private boolean dfs(int[] arr, int[] suf, int n, int idx, int rem, Set<Long> dead) {
        if (rem == 0) return true;
        if (idx == n || rem < 0 || rem > suf[idx]) return false;
        long key = ((long) idx << 20) | rem;
        if (dead.contains(key)) return false;
        if (arr[idx] <= rem && dfs(arr, suf, n, idx + 1, rem - arr[idx], dead)) return true;
        if (dfs(arr, suf, n, idx + 1, rem, dead)) return true;
        dead.add(key);
        return false;
    }
}
