class Solution {
    public int[] getSubarrayBeauty(int[] nums, int k, int x) {
        int n = nums.length;
        int[] cnt = new int[101];
        int[] ans = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            cnt[nums[i] + 50]++;
            if (i >= k) {
                cnt[nums[i - k] + 50]--;
            }
            if (i >= k - 1) {
                int acc = 0;
                int beauty = 0;
                for (int v = 0; v < 50; v++) {
                    acc += cnt[v];
                    if (acc >= x) {
                        beauty = v - 50;
                        break;
                    }
                }
                ans[i - k + 1] = beauty;
            }
        }
        return ans;
    }
}
