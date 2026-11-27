class Solution {
    public long countPairsLessThanTarget(int[] nums, int target) {
        int n = nums.length;
        if (n < 2) {
            return 0L;
        }
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int p = lo;

        long ans = 0L;
        int l = 0, r = n - 1;
        while (l < r) {
            if ((long) nums[(p + l) % n] + nums[(p + r) % n] < target) {
                ans += (r - l);
                l++;
            } else {
                r--;
            }
        }
        return ans;
    }
}
