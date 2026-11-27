class Solution {
    public int waysToMakeFair(int[] nums) {
        long rightEven = 0, rightOdd = 0;
        for (int i = 0; i < nums.length; i++) {
            if ((i & 1) == 0) {
                rightEven += nums[i];
            } else {
                rightOdd += nums[i];
            }
        }
        long leftEven = 0, leftOdd = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            if ((i & 1) == 0) {
                rightEven -= nums[i];
            } else {
                rightOdd -= nums[i];
            }
            if (leftEven + rightOdd == leftOdd + rightEven) {
                ans++;
            }
            if ((i & 1) == 0) {
                leftEven += nums[i];
            } else {
                leftOdd += nums[i];
            }
        }
        return ans;
    }
}
