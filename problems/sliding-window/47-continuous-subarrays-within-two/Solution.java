class Solution {
    public long continuousSubarrays(int[] nums) {
        Deque<Integer> maxDq = new ArrayDeque<>();
        Deque<Integer> minDq = new ArrayDeque<>();
        int left = 0;
        long total = 0;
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
            while ((long) nums[maxDq.peekFirst()] - nums[minDq.peekFirst()] > 2) {
                left++;
                if (maxDq.peekFirst() < left) {
                    maxDq.pollFirst();
                }
                if (minDq.peekFirst() < left) {
                    minDq.pollFirst();
                }
            }
            total += right - left + 1;
        }
        return total;
    }
}
