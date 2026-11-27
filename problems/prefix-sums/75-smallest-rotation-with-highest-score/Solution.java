class Solution {
    public int bestRotation(int[] nums) {
        int n = nums.length;
        int[] bad = new int[n];
        for (int i = 0; i < n; i++) {
            int idx = (i - nums[i] + 1 + n) % n;
            bad[idx]--;
        }
        int bestScore = Integer.MIN_VALUE;
        int bestK = 0;
        int cur = 0;
        for (int k = 0; k < n; k++) {
            cur += bad[k] + (k > 0 ? 1 : 0);
            if (cur > bestScore) {
                bestScore = cur;
                bestK = k;
            }
        }
        return bestK;
    }
}
