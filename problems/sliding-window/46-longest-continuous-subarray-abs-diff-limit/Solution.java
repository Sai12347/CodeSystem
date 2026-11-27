class Solution {
    public int longestSubarray(int[] nums, int limit) {
        Deque<Integer> maxDq = new ArrayDeque<>();
        Deque<Integer> minDq = new ArrayDeque<>();
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            while (!maxDq.isEmpty() && nums[maxDq.peekLast()] <= val) {
                maxDq.pollLast();
            }
            maxDq.offerLast(right);
            while (!minDq.isEmpty() && nums[minDq.peekLast()] >= val) {
                minDq.pollLast();
            }
            minDq.offerLast(right);
            while ((long) nums[maxDq.peekFirst()] - nums[minDq.peekFirst()] > limit) {
                left++;
                if (maxDq.peekFirst() < left) {
                    maxDq.pollFirst();
                }
                if (minDq.peekFirst() < left) {
                    minDq.pollFirst();
                }
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
