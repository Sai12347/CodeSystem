class Solution {
    public int[] runningKthSmallest(int[] nums, int k) {
        int n = nums.length;
        int[] res = new int[n];
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            if (maxHeap.size() < k) {
                maxHeap.offer(x);
            } else if (x < maxHeap.peek()) {
                maxHeap.poll();
                maxHeap.offer(x);
            }
            res[i] = maxHeap.size() == k ? maxHeap.peek() : -1;
        }
        return res;
    }
}
