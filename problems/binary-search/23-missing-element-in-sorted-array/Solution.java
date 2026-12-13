class Solution {
    public int missingElement(int[] nums, int k) {
        int lo = 0, hi = nums.length;
        long base = nums[0];
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            long missing = (long) nums[mid] - base - mid;
            if (missing < k) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return (int) (base + lo - 1 + k);
    }
}
