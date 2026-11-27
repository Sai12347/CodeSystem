class Solution {
    public int constrainedSubsetSum(int[] nums, int k) {
        int n = nums.length;
        int[] dp = new int[n];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int ans = nums[0];
        for (int i = 0; i < n; i++) {
            if (!q.isEmpty() && q.peekFirst() < i - k) {
                q.pollFirst();
            }
            int maxPrev = !q.isEmpty() ? dp[q.peekFirst()] : 0;
            dp[i] = nums[i] + Math.max(0, maxPrev);
            ans = Math.max(ans, dp[i]);
            while (!q.isEmpty() && dp[q.peekLast()] <= dp[i]) {
                q.pollLast();
            }
            q.offerLast(i);
        }
        return ans;
    }
}
