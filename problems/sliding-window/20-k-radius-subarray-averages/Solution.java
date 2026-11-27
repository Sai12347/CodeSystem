class Solution {
    public int[] getAverages(int[] nums, int k) {
        int n = nums.length;
        if (k == 0) {
            return Arrays.copyOf(nums, n);
        }
        int[] ans = new int[n];
        Arrays.fill(ans, -1);
        long win = 2L * k + 1;
        if (win > n) {
            return ans;
        }
        int w = (int) win;
        long windowSum = 0;
        for (int i = 0; i < w; i++) {
            windowSum += nums[i];
        }
        ans[k] = (int) (windowSum / w);
        for (int i = w; i < n; i++) {
            windowSum += nums[i] - nums[i - w];
            ans[i - k] = (int) (windowSum / w);
        }
        return ans;
    }
}
