class Solution {
    public boolean hasPairWithSum(int[] nums, int target) {
        int n = nums.length;
        if (n < 2) {
            return false;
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
        int left = lo;
        int right = (lo - 1 + n) % n;
        while (left != right) {
            long s = (long) nums[left] + nums[right];
            if (s == target) {
                return true;
            }
            if (s < target) {
                left = (left + 1) % n;
            } else {
                right = (right - 1 + n) % n;
            }
        }
        return false;
    }
}
