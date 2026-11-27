class Solution {
    public long[] getFinalState(int[] nums, int k, int multiplier) {
        int n = nums.length;
        long[] res = new long[n];
        PriorityQueue<long[]> pq = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Long.compare(a[0], b[0]);
            }
            return Long.compare(a[1], b[1]);
        });
        for (int i = 0; i < n; i++) {
            res[i] = nums[i];
            pq.offer(new long[]{res[i], i});
        }
        for (int step = 0; step < k; step++) {
            long[] top = pq.poll();
            top[0] *= multiplier;
            res[(int) top[1]] = top[0];
            pq.offer(top);
        }
        return res;
    }
}
