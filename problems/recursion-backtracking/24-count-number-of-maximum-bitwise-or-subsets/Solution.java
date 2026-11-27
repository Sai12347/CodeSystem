class Solution {
    public int countMaxOrSubsets(int[] nums) {
        int n = nums.length;
        int maxOr = 0;
        for (int x : nums) maxOr |= x;
        int[] suf = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] | nums[i];
        return dfs(nums, suf, maxOr, 0, 0);
    }

    private int dfs(int[] nums, int[] suf, int maxOr, int idx, int cur) {
        if (cur == maxOr) return 1 << (nums.length - idx);
        if (idx == nums.length || (cur | suf[idx]) < maxOr) return 0;
        return dfs(nums, suf, maxOr, idx + 1, cur | nums[idx])
             + dfs(nums, suf, maxOr, idx + 1, cur);
    }
}
