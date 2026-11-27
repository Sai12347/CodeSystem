class Solution {
    public int maxOfWindowMinimums(int[] nums, int k) {
        int n = nums.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int best = Integer.MIN_VALUE;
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
                int val = nums[dq[head]];
                if (val > best) {
                    best = val;
                }
            }
        }
        return best;
    }
}
