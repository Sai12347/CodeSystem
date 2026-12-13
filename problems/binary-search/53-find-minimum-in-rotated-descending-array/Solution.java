class Solution {
    public int findMinRotatedDescending(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (nums[mid] <= nums[0]) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return nums[lo];
    }
}
