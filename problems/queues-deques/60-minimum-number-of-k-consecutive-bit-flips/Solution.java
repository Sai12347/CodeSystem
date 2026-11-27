class Solution {
    public int minKBitFlips(int[] nums, int k) {
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int flips = 0;
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            while (!q.isEmpty() && q.peekFirst() <= i - k) {
                q.pollFirst();
            }
            if ((nums[i] + q.size()) % 2 == 0) {
                if (i + k > n) return -1;
                flips++;
                q.offerLast(i);
            }
        }
        return flips;
    }
}
