class Solution {
    public int closestInRotated(int[] nums, int target) {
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

        lo = 0;
        hi = n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[(p + mid) % n] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }

        if (lo == 0) {
            return nums[p];
        }
        if (lo == n) {
            return nums[(p + n - 1) % n];
        }
        int leftVal = nums[(p + lo - 1) % n];
        int rightVal = nums[(p + lo) % n];
        long dLeft = Math.abs((long) leftVal - target);
        long dRight = Math.abs((long) rightVal - target);
        return dLeft <= dRight ? leftVal : rightVal;
    }
}
