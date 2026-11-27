class Solution {
    public int shortestSubarray(int[] nums, int k) {
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int minLen = n + 1;
        for (int i = 0; i <= n; i++) {
            while (!q.isEmpty() && prefix[i] - prefix[q.peekFirst()] >= k) {
                minLen = Math.min(minLen, i - q.pollFirst());
            }
            while (!q.isEmpty() && prefix[i] <= prefix[q.peekLast()]) {
                q.pollLast();
            }
            q.offerLast(i);
        }
        return minLen <= n ? minLen : -1;
    }
}
