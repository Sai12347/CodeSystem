class Solution {
    public long maxWaterSingleValley(int[] height) {
        int n = height.length;
        if (n < 3) {
            return 0L;
        }
        int[] rightMax = new int[n];
        rightMax[n - 1] = height[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            rightMax[i] = Math.max(height[i], rightMax[i + 1]);
        }
        int leftMax = 0;
        long best = 0;
        long cur = 0;
        for (int i = 0; i < n; i++) {
            int h = height[i];
            if (h > leftMax) {
                leftMax = h;
            }
            int bound = Math.min(leftMax, rightMax[i]);
            int w = bound - h;
            if (w > 0) {
                cur += w;
                if (cur > best) {
                    best = cur;
                }
            } else {
                cur = 0;
            }
        }
        return best;
    }
}
