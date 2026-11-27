class Solution {
    public boolean isMajorityElement(int[] nums, int target) {
        int n = nums.length;
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int idx = lo + n / 2;
        return idx < n && nums[idx] == target;
    }
}
