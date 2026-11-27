class Solution {
    public int[] sortKSortedArray(int[] nums, int k) {
        int n = nums.length;
        int[] res = new int[n];
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        int init = Math.min(k + 1, n);
        for (int i = 0; i < init; i++) {
            pq.offer(nums[i]);
        }
        int out = 0;
        for (int i = init; i < n; i++) {
            res[out++] = pq.poll();
            pq.offer(nums[i]);
        }
        while (!pq.isEmpty()) {
            res[out++] = pq.poll();
        }
        return res;
    }
}
