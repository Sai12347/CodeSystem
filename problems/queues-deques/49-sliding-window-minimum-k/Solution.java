class Solution {
    public int[] minSlidingWindow(int[] nums, int k) {
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            while (!q.isEmpty() && nums[q.peekLast()] >= nums[i]) {
                q.pollLast();
            }
            q.offerLast(i);
            if (q.peekFirst() <= i - k) {
                q.pollFirst();
            }
            if (i >= k - 1) {
                res[i - k + 1] = nums[q.peekFirst()];
            }
        }
        return res;
    }
}
