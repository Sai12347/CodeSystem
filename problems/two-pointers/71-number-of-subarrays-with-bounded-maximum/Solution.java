class Solution {
    public int numSubarrayBoundedMax(int[] nums, int left, int right) {
        int ans = 0;
        int lastBad = -1;
        int lastValid = -1;
        for (int i = 0; i < nums.length; i++) {
            int x = nums[i];
            if (x > right) {
                lastBad = i;
            } else if (x >= left) {
                lastValid = i;
            }
            if (lastValid > lastBad) {
                ans += lastValid - lastBad;
            }
        }
        return ans;
    }
}
