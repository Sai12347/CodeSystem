class Solution {
    public int countInRange(int[] nums, int low, int high) {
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

        int l = 0, r = n;
        while (l < r) {
            int mid = (l + r) >>> 1;
            if (nums[(pivot + mid) % n] < low) {
                l = mid + 1;
            } else {
                r = mid;
            }
        }
        int left = l;

        l = 0;
        r = n;
        while (l < r) {
            int mid = (l + r) >>> 1;
            if (nums[(pivot + mid) % n] <= high) {
                l = mid + 1;
            } else {
                r = mid;
            }
        }
        return l - left;
    }
}
