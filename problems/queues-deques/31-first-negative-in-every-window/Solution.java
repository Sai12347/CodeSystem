class Solution {
    public int[] firstNegativeInWindow(int[] nums, int k) {
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            if (nums[i] < 0) q.offer(i);
            if (i >= k - 1) {
                while (!q.isEmpty() && q.peek() <= i - k) q.poll();
                res[i - k + 1] = q.isEmpty() ? 0 : nums[q.peek()];
            }
        }
        return res;
    }
}
