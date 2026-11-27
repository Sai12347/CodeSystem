class Solution {
    public int smallestDivisor(int[] nums, int threshold) {
        int lo = 1, hi = 0;
        for (int x : nums) {
            if (x > hi) hi = x;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long total = 0L;
            for (int x : nums) {
                total += (x + mid - 1) / mid;
            }
            if (total <= threshold) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
