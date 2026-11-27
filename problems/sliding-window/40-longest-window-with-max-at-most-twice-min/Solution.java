class Solution {
    public int longestValidSubarray(int[] nums) {
        Deque<Integer> maxD = new ArrayDeque<>();
        Deque<Integer> minD = new ArrayDeque<>();
        int l = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            int val = nums[r];
            while (!maxD.isEmpty() && nums[maxD.peekLast()] <= val) {
                maxD.pollLast();
            }
            maxD.offerLast(r);
            while (!minD.isEmpty() && nums[minD.peekLast()] >= val) {
                minD.pollLast();
            }
            minD.offerLast(r);
            while (nums[maxD.peekFirst()] > 2L * nums[minD.peekFirst()]) {
                l++;
                if (maxD.peekFirst() < l) maxD.pollFirst();
                if (minD.peekFirst() < l) minD.pollFirst();
            }
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;
    }
}
