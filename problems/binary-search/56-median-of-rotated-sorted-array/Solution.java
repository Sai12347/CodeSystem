class Solution {
    public double medianOfRotated(int[] nums) {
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
        if (n % 2 == 1) {
            return (double) nums[(p + n / 2) % n];
        }
        long a = nums[(p + n / 2 - 1) % n];
        long b = nums[(p + n / 2) % n];
        return (a + b) / 2.0;
    }
}
