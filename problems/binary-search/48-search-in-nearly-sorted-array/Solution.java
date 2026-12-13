class Solution {
    public int searchNearlySorted(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) {
                return mid;
            }
            if (mid - 1 >= lo && nums[mid - 1] == target) {
                return mid - 1;
            }
            if (mid + 1 <= hi && nums[mid + 1] == target) {
                return mid + 1;
            }
            if (nums[mid] > target) {
                hi = mid - 2;
            } else {
                lo = mid + 2;
            }
        }
        return -1;
    }
}
