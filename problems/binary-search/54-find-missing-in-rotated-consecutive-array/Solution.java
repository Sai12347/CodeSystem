class Solution {
    public int findMissingInRotated(int[] nums) {
        int n = nums.length;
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
        int start = nums[p];

        lo = 0;
        hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[(p + mid) % n] - start == mid) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return start + lo;
    }
}
