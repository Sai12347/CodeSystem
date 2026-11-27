class Solution {
    public int[] maxSumOfThreeSubarrays(int[] nums, int k) {
        int n = nums.length;
        int m = n - k + 1;
        long[] w = new long[m];
        long cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        w[0] = cur;
        for (int i = k; i < n; i++) {
            cur += nums[i] - nums[i - k];
            w[i - k + 1] = cur;
        }

        int[] left = new int[m];
        int bestIdx = 0;
        for (int i = 0; i < m; i++) {
            if (w[i] > w[bestIdx]) bestIdx = i;
            left[i] = bestIdx;
        }

        int[] right = new int[m];
        bestIdx = m - 1;
        for (int i = m - 1; i >= 0; i--) {
            if (w[i] >= w[bestIdx]) bestIdx = i;
            right[i] = bestIdx;
        }

        long bestSum = -1;
        int[] ans = new int[]{0, k, 2 * k};
        for (int j = k; j < m - k; j++) {
            int l = left[j - k];
            int r = right[j + k];
            long total = w[l] + w[j] + w[r];
            if (total > bestSum) {
                bestSum = total;
                ans[0] = l;
                ans[1] = j;
                ans[2] = r;
            }
        }
        return ans;
    }
}
