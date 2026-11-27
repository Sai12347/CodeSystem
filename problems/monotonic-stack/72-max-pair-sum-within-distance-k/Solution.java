class Solution {
    public long maxPairSumWithinK(int[] nums, int k) {
        int n = nums.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        dq[tail++] = 0;
        long ans = Long.MIN_VALUE;
        for (int j = 1; j < n; j++) {
            while (head < tail && dq[head] < j - k) {
                head++;
            }
            long cand = (long) nums[dq[head]] + (long) nums[j];
            if (cand > ans) {
                ans = cand;
            }
            while (head < tail && nums[dq[tail - 1]] <= nums[j]) {
                tail--;
            }
            dq[tail++] = j;
        }
        return ans;
    }
}
