class Solution {
    public int countTargetInRotated(int[] nums, int target) {
        int n = nums.length;
        int r = n - 1;
        while (r > 0 && nums[r] == nums[0]) {
            r--;
        }
        int tailCnt = n - 1 - r;
        if (r == 0) {
            return nums[0] == target ? n : 0;
        }
        int ans = (target == nums[0]) ? tailCnt : 0;
        if (nums[0] < nums[r]) {
            return ans + countSorted(nums, 0, r, target);
        }
        int lo = 0, hi = r;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] >= nums[0]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int p = lo;
        return ans + countSorted(nums, 0, p - 1, target) + countSorted(nums, p, r, target);
    }
    private int countSorted(int[] nums, int l, int h, int target) {
        int lo = l, hi = h + 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int first = lo;
        lo = first;
        hi = h + 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] <= target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo - first;
    }
}
