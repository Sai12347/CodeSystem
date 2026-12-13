class Solution {
    public int findCeil(int[] nums, int target) {
        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int pivot = lo;
        lo = 0;
        hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[(pivot + mid) % n] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo == n ? -1 : nums[(pivot + lo) % n];
    }
}
