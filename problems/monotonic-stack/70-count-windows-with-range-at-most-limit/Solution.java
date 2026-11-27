class Solution {
    public int countFixedWindowsWithinLimit(int[] nums, int k, int limit) {
        int n = nums.length;
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            while (maxH < maxT && maxDq[maxH] <= i - k) {
                maxH++;
            }
            while (minH < minT && minDq[minH] <= i - k) {
                minH++;
            }
            int x = nums[i];
            while (maxH < maxT && nums[maxDq[maxT - 1]] <= x) {
                maxT--;
            }
            while (minH < minT && nums[minDq[minT - 1]] >= x) {
                minT--;
            }
            maxDq[maxT++] = i;
            minDq[minT++] = i;
            if (i >= k - 1 && (long) nums[maxDq[maxH]] - (long) nums[minDq[minH]] <= limit) {
                ans++;
            }
        }
        return ans;
    }
}
