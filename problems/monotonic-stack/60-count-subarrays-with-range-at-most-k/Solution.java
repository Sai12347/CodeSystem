class Solution {
    public long countSubarraysRangeAtMostK(int[] nums, int k) {
        int n = nums.length;
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        int left = 0;
        long ans = 0;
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
            while ((long) nums[maxDq[maxH]] - (long) nums[minDq[minH]] > k) {
                left++;
                if (maxDq[maxH] < left) {
                    maxH++;
                }
                if (minDq[minH] < left) {
                    minH++;
                }
            }
            ans += right - left + 1;
        }
        return ans;
    }
}
