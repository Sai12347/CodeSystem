class Solution {
    public int[] circularWindowMax(int[] nums, int k) {
        int n = nums.length;
        int[] ext = new int[n + k - 1];
        System.arraycopy(nums, 0, ext, 0, n);
        for (int i = 0; i < k - 1; i++) {
            ext[n + i] = nums[i];
        }
        Deque<Integer> dq = new ArrayDeque<>();
        int[] res = new int[n];
        for (int i = 0; i < ext.length; i++) {
            while (!dq.isEmpty() && dq.peekFirst() <= i - k) {
                dq.pollFirst();
            }
            while (!dq.isEmpty() && ext[dq.peekLast()] <= ext[i]) {
                dq.pollLast();
            }
            dq.addLast(i);
            if (i >= k - 1) {
                res[i - k + 1] = ext[dq.peekFirst()];
            }
        }
        return res;
    }
}
