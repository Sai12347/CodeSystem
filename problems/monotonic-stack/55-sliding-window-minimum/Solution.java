class Solution {
    public int[] minSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] res = new int[n - k + 1];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) {
            while (head < tail && dq[head] <= i - k) {
                head++;
            }
            int x = nums[i];
            while (head < tail && nums[dq[tail - 1]] >= x) {
                tail--;
            }
            dq[tail++] = i;
            if (i >= k - 1) {
                res[i - k + 1] = nums[dq[head]];
            }
        }
        return res;
    }
}
