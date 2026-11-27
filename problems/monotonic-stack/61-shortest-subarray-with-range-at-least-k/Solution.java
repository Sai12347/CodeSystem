class Solution {
    public int shortestSubarrayRangeAtLeastK(int[] nums, int k) {
        int n = nums.length;
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        int left = 0;
        int best = n + 1;
        for (int right = 0; right < n; right++) {
            int x = nums[right];
            while (maxH < maxT && nums[maxDq[maxT - 1]] <= x) {
                maxT--;
            }
            while (minH < minT && nums[minDq[minT - 1]] >= x) {
                minT--;
            }
            maxDq[maxT++] = right;
            minDq[minT++] = right;
            while (left <= right && (long) nums[maxDq[maxH]] - (long) nums[minDq[minH]] >= k) {
                int len = right - left + 1;
                if (len < best) {
                    best = len;
                }
                left++;
                if (maxDq[maxH] < left) {
                    maxH++;
                }
                if (minDq[minH] < left) {
                    minH++;
                }
            }
        }
        return best <= n ? best : -1;
    }
}
