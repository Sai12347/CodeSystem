class Solution {
    public int minimizeArrayValue(int[] nums) {
        int lo = 0, hi = 0;
        for (int x : nums) {
            if (x > hi) {
                hi = x;
            }
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long pref = 0;
            boolean ok = true;
            for (int i = 0; i < nums.length; i++) {
                pref += nums[i];
                if (pref > (long) mid * (i + 1)) {
                    ok = false;
                    break;
                }
            }
            if (ok) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
