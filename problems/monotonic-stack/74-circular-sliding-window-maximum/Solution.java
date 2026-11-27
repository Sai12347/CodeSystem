class Solution {
    public int[] circularMaxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] res = new int[n];
        int total = n + k - 1;
        int[] dq = new int[total];
        int head = 0, tail = 0;
        for (int idx = 0; idx < total; idx++) {
            int val = nums[idx % n];
            while (head < tail && nums[dq[tail - 1] % n] <= val) {
                tail--;
            }
            dq[tail++] = idx;
            if (dq[head] <= idx - k) {
                head++;
            }
            if (idx >= k - 1) {
                res[idx - k + 1] = nums[dq[head] % n];
            }
        }
        return res;
    }
}
