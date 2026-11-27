class Solution {
    public int minimumAverageDifference(int[] nums) {
        int n = nums.length;
        long total = 0;
        for (int x : nums) {
            total += x;
        }
        long left = 0;
        long bestDiff = Long.MAX_VALUE;
        int bestIdx = 0;
        for (int i = 0; i < n; i++) {
            left += nums[i];
            long leftAvg = left / (i + 1);
            int rightCnt = n - i - 1;
            long rightAvg = rightCnt > 0 ? (total - left) / rightCnt : 0;
            long diff = Math.abs(leftAvg - rightAvg);
            if (diff < bestDiff) {
                bestDiff = diff;
                bestIdx = i;
            }
        }
        return bestIdx;
    }
}
