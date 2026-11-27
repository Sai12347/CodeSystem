class Solution {
    public int[] maxIndexDiffInWindow(int[] nums, int k) {
        ArrayDeque<Integer> maxQ = new ArrayDeque<>();
        ArrayDeque<Integer> minQ = new ArrayDeque<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (!maxQ.isEmpty() && nums[maxQ.peekLast()] < x) maxQ.pollLast();
            maxQ.offerLast(i);
            while (!minQ.isEmpty() && nums[minQ.peekLast()] > x) minQ.pollLast();
            minQ.offerLast(i);
            if (maxQ.peekFirst() <= i - k) maxQ.pollFirst();
            if (minQ.peekFirst() <= i - k) minQ.pollFirst();
            if (i >= k - 1) {
                res[i - k + 1] = maxQ.peekFirst() - minQ.peekFirst();
            }
        }
        return res;
    }
}
